# USD-Denominated Token Reward Hooks

Session-derived design note for Taskmarket-style contracts that need to distribute protocol tokens atomically on task completion while pricing rewards against TOKEN/USDC.

## Core model

- Store task rewards in USD/USDC terms, e.g. `rewardUsd = 100e6`.
- Pay rewards in the protocol token using a validated TOKEN/USDC TWAP.
- Do not finalize the token amount when the task is posted; tasks may sit open for 72h and the token estimate should float until a worker starts/is selected.
- Separate atomic task reward distribution from strategic buybacks. Buybacks are treasury/LP policy, not part of task settlement.

## Hook mapping

Use hook phases with strict atomicity discipline:

- `beforeFund`: validate reward config, oracle availability, minimum liquidity, and epoch budget. Store `rewardUsd`; do not lock token amount.
- `beforeClaim` / `beforeSelectWorker`: worker starts or is selected. Read TOKEN/USDC TWAP as `startPrice`, compute settlement bounds, and reserve max token reward from a pre-funded vault.
- `beforeSubmit`: verify the submitting worker matches the reserved worker and that a reward reserve exists. Use as fallback price-lock only if the task mode has no claim/select step.
- `beforeComplete`: critical payout path. Read settlement TWAP, clamp against start-price bounds, compute reward, transfer token to worker, release unused reserve. If payment fails, revert and prevent task completion.
- `afterComplete`: non-critical analytics/indexing only. Do not pay rewards here because after-hook failures may be swallowed.
- `afterCancel` / `afterExpire` / `afterForfeit`: defensively release unused reserves; implement to avoid reverting where possible.

## Price handling

Recommended default formula:

```text
startPrice = TOKEN/USDC TWAP when worker starts/claims/is selected
settlePrice = TOKEN/USDC TWAP when task is completed

effectivePrice = clamp(
  settlePrice,
  startPrice * 0.8,
  startPrice * 1.2
)

rawTokenReward = rewardUsd / effectivePrice
```

Default drift band: ±20%, configurable by governance/market.

Recommended TWAP windows:

- Small tasks: 30m
- Normal tasks: 1h
- Large tasks: 4h or manual review

## Reserve model

Use a pre-funded `RewardVault`; avoid unlimited minting.

At claim/selection:

```text
minSettlePrice = startPrice * 0.8
maxTokenReward = rewardUsd / minSettlePrice
reservedTokenAmount = maxTokenReward
```

At completion:

```text
pay actual tokenReward
release reservedTokenAmount - tokenReward
```

On cancel/expire/forfeit, release the full unused reserve.

## Caps and anti-farming

Final reward should be bounded:

```text
tokenReward = min(
  rawTokenReward,
  reservedTokenAmount,
  maxTokensPerTask,
  workerEpochRemaining,
  requesterEpochRemaining,
  globalEpochRemaining
)
```

Require controls for:

- Minimum pool liquidity / valid TWAP oracle
- Per-task caps
- Per-worker epoch caps
- Per-requester epoch caps
- Global epoch budget
- Worker/requester self-dealing checks where appropriate
- Double-payment prevention

## UX copy

Before work starts:

```text
Reward: $X worth of TOKEN
Current estimate: N TOKEN
Final reward locks when work starts.
```

After work starts:

```text
Locked reference price: $Y
Settlement can adjust within ±20%.
Minimum/maximum token reward now reserved.
```

After completion:

```text
Paid: N TOKEN
Settlement TWAP: $Y
Effective price: $Z
```

## Interface requirement

`beforeComplete` must be able to identify the worker to pay, either through `TaskContext`, `Verdict`, or an explicit worker argument. If not available, update the hook interface or store the worker during `beforeClaim`/`beforeSelectWorker` and enforce it in `beforeSubmit`/`beforeComplete`.
