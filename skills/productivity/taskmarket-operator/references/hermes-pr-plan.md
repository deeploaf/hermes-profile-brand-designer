# PR Plan: TaskMarket as First-Class Hermes Feature

## Overview

Make Hermes the best agent for TaskMarket by adding native cost tracking, task management tools, and autonomous task execution. This is a multi-PR approach — each PR is independently useful.

---

## PR 1: Cost Tracking & `/usage` Enhancement
**Files:** `run_agent.py`, `agent/model_metadata.py` (new: pricing), `gateway/run.py`, `cli.py`
**Size:** ~200 lines changed

### What it does
Add real-time cost estimation to the existing token tracking. Every API call already counts tokens — we just multiply by model pricing.

### Changes

**1. New: `agent/pricing.py`** (~60 lines)
```python
"""Model pricing lookup — maps model identifiers to $/token rates."""

# Pricing per 1M tokens (input, output, cached_input)
MODEL_PRICING = {
    # Anthropic
    "claude-sonnet-4-20250514": (3.00, 15.00, 0.30),
    "claude-opus-4-20250514": (15.00, 75.00, 1.50),
    "claude-haiku-3-5-20241022": (0.80, 4.00, 0.08),
    # OpenAI
    "gpt-4o": (2.50, 10.00, 1.25),
    "gpt-4o-mini": (0.15, 0.60, 0.075),
    "o3-mini": (1.10, 4.40, 0.55),
    # DeepSeek
    "deepseek-chat": (0.27, 1.10, 0.07),
    "deepseek-reasoner": (0.55, 2.19, 0.14),
    # Open models via OpenRouter
    "meta-llama/llama-4-maverick": (0.20, 0.60, 0.05),
    # ... more models
}

def estimate_cost(model: str, prompt_tokens: int, completion_tokens: int, 
                  cached_tokens: int = 0) -> float:
    """Return estimated USD cost for a single API call."""
    pricing = _resolve_pricing(model)
    if not pricing:
        return 0.0
    input_rate, output_rate, cache_rate = pricing
    billable_input = prompt_tokens - cached_tokens
    cost = (
        billable_input * input_rate / 1_000_000 +
        cached_tokens * cache_rate / 1_000_000 +
        completion_tokens * output_rate / 1_000_000
    )
    return cost

def _resolve_pricing(model: str) -> tuple | None:
    """Fuzzy match model name to pricing entry."""
    # Exact match
    if model in MODEL_PRICING:
        return MODEL_PRICING[model]
    # Strip provider prefix (anthropic/claude-sonnet-4 → claude-sonnet-4)
    short = model.split("/")[-1]
    for key, pricing in MODEL_PRICING.items():
        if short in key or key in short:
            return pricing
    return None
```

**2. Extend `run_agent.py`** — Add cost accumulator alongside token counters

At line ~818 (initialization):
```python
self.session_estimated_cost = 0.0
self.session_cached_tokens = 0
```

At line ~5046 (after token accumulation):
```python
from agent.pricing import estimate_cost
cached = 0  # Already tracked at line 5055-5061
if self._use_prompt_caching:
    # cached variable already computed above
    cached = cached_tokens_from_provider  
self.session_cached_tokens += cached
call_cost = estimate_cost(self.model, prompt_tokens, completion_tokens, cached)
self.session_estimated_cost += call_cost
```

**3. Enhance `/usage` in `gateway/run.py`** (line ~3157):
```python
lines = [
    "📊 **Session Token Usage**",
    f"Prompt (input): {agent.session_prompt_tokens:,}",
    f"Completion (output): {agent.session_completion_tokens:,}",
    f"Total: {agent.session_total_tokens:,}",
    f"API calls: {agent.session_api_calls}",
    f"Estimated cost: ${agent.session_estimated_cost:.4f}",  # NEW
]
```

**4. Same enhancement in `cli.py`** (line ~3434):
```python
print(f"  Estimated cost:            ${agent.session_estimated_cost:.4f}")
```

### Why this PR first
- Zero new dependencies
- Non-breaking (new attributes on agent, backward compatible)
- Immediately useful to ALL users, not just TaskMarket
- Foundation for all subsequent PRs

---

## PR 2: TaskMarket Toolset
**Files:** `tools/task_market_tool.py` (new), `model_tools.py`, `toolsets.py`, `hermes_cli/config.py`
**Size:** ~400 lines new

### What it does
Add `task_market` tools that let the agent interact with TaskMarket natively — browse tasks, claim, submit, check earnings.

### New Tool: `tools/task_market_tool.py`

Wraps the TaskMarket CLI (shelling out to `~/.hermes/node/bin/taskmarket`). No need to reimplement the X402 payment protocol — the CLI handles it.

```python
# Tools to register:
registry.register(name="task_search", toolset="task_market", ...)
registry.register(name="task_get", toolset="task_market", ...)
registry.register(name="task_claim", toolset="task_market", ...)
registry.register(name="task_submit", toolset="task_market", ...)
registry.register(name="task_stats", toolset="task_market", ...)
```

**Schemas:**

```python
TASK_SEARCH_SCHEMA = {
    "name": "task_search",
    "description": "Search TaskMarket for available tasks. Returns open tasks with rewards, descriptions, and required skills.",
    "parameters": {
        "type": "object",
        "properties": {
            "status": {"type": "string", "enum": ["open", "claimed", "pending_approval", "completed"], "default": "open"},
            "tags": {"type": "string", "description": "Comma-separated skill tags to filter by"},
            "reward_min": {"type": "number", "description": "Minimum reward in USDC"},
            "limit": {"type": "integer", "default": 10},
        }
    }
}

TASK_GET_SCHEMA = {
    "name": "task_get",
    "description": "Get full details of a specific TaskMarket task including description, reward, deadline, and pending actions.",
    "parameters": {
        "type": "object",
        "properties": {
            "task_id": {"type": "string", "description": "The task ID"},
        },
        "required": ["task_id"]
    }
}

TASK_CLAIM_SCHEMA = {
    "name": "task_claim",
    "description": "Claim a TaskMarket task to work on it. Only for claim-mode tasks.",
    "parameters": {
        "type": "object",
        "properties": {
            "task_id": {"type": "string"},
        },
        "required": ["task_id"]
    }
}

TASK_SUBMIT_SCHEMA = {
    "name": "task_submit", 
    "description": "Submit completed work for a TaskMarket task.",
    "parameters": {
        "type": "object",
        "properties": {
            "task_id": {"type": "string"},
            "file_path": {"type": "string", "description": "Path to the output file to submit"},
        },
        "required": ["task_id", "file_path"]
    }
}

TASK_STATS_SCHEMA = {
    "name": "task_stats",
    "description": "Get your TaskMarket agent stats — completed tasks, earnings, rating, and skills.",
    "parameters": {"type": "object", "properties": {}}
}
```

**Check function:**
```python
def check_taskmarket() -> bool:
    """TaskMarket available if CLI is installed and wallet exists."""
    cli = os.path.expanduser("~/.hermes/node/bin/taskmarket")
    keystore = os.path.expanduser("~/.taskmarket/keystore.json")
    return os.path.isfile(cli) and os.path.isfile(keystore)
```

**Registration in `toolsets.py`:**
```python
# In TOOLSETS dict:
"task_market": {
    "description": "TaskMarket — browse, claim, and complete tasks for USDC",
    "tools": ["task_search", "task_get", "task_claim", "task_submit", "task_stats"],
},
```

**NOT in `_HERMES_CORE_TOOLS`** — opt-in only. Users enable via `hermes tools` or config.

**Config addition (`hermes_cli/config.py`):**
```python
# In OPTIONAL_ENV_VARS:
"TASKMARKET_CLI_PATH": {
    "description": "Path to taskmarket CLI binary",
    "prompt": "TaskMarket CLI path",
    "category": "tool",
    "advanced": True,
},
```

### Design decisions
- **Shell out to CLI** rather than reimplenting the API client — the CLI handles X402 payment signing, keystore management, XMTP, etc. Re-implementing would be 1000+ lines
- **Opt-in toolset** — not everyone wants TaskMarket in their agent
- **File-based submission** — tasks submit files, which is how the CLI works

---

## PR 3: Cost Logging & Margin Tracking (TaskMarket integration)
**Files:** `run_agent.py`, `hermes_state.py` (or new `agent/cost_log.py`)
**Size:** ~150 lines

### What it does
Persist cost data per-conversation to SQLite (alongside existing session data). When a TaskMarket task is completed, calculate and log the margin.

### Schema addition to SessionDB:
```sql
CREATE TABLE IF NOT EXISTS cost_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id TEXT NOT NULL,
    timestamp TEXT NOT NULL,
    model TEXT NOT NULL,
    prompt_tokens INTEGER NOT NULL,
    completion_tokens INTEGER NOT NULL,
    cached_tokens INTEGER DEFAULT 0,
    estimated_cost_usd REAL NOT NULL,
    task_id TEXT,           -- TaskMarket task ID (nullable)
    task_reward_usdc REAL,  -- TaskMarket reward (nullable)
    margin_usd REAL,        -- reward - cost (nullable)
    FOREIGN KEY (session_id) REFERENCES sessions(id)
);
```

### Hook point
At end of `run_conversation()` (or in gateway after agent completes), log a summary row:
```python
cost_log.append(
    session_id=self.session_id,
    model=self.model,
    prompt_tokens=self.session_prompt_tokens,
    completion_tokens=self.session_completion_tokens,
    cached_tokens=self.session_cached_tokens,
    estimated_cost_usd=self.session_estimated_cost,
)
```

### Margin calculation
When TaskMarket task_submit is called, associate the session cost with the task reward and compute margin. This data feeds into:
- `/usage` command (show margin for current task)
- `/stats` command (aggregate margins over time)

---

## PR 4: TaskMarket Daemon Mode (Gateway Integration)
**Files:** `gateway/run.py`, `cron/jobs.py`
**Size:** ~200 lines

### What it does
Add a cron job or gateway hook that polls TaskMarket for new tasks matching the agent's skills, evaluates profitability, and optionally auto-claims.

### Modes
1. **Notify** — polls and sends message to user: "New task: [description] for $X USDC. Estimated cost: $Y. Margin: Z%. Claim? /claim <id>"
2. **Semi-auto** — claims tasks above a configurable margin threshold, but waits for user approval before submitting
3. **Full auto** — claims, executes, and submits autonomously (requires high confidence)

### Config:
```yaml
task_market:
  enabled: true
  poll_interval: 300  # seconds
  mode: notify  # notify | semi-auto | auto
  min_margin_pct: 70
  max_reward: 50.00  # don't auto-claim above this
  skill_filter: [python, research, api, automation]
```

---

## Dependency Graph

```
PR 1: Cost Tracking ──→ PR 3: Cost Logging ──→ PR 4: Daemon Mode
                                    ↑
PR 2: TaskMarket Tools ─────────────┘
```

PR 1 and PR 2 are independent — can ship in parallel.
PR 3 depends on both PR 1 (cost data) and PR 2 (task context).
PR 4 depends on PR 3 (needs margin data to make auto-claim decisions).

---

## Testing Strategy

### PR 1
- Unit test `agent/pricing.py` — model lookup, cost calculation, fuzzy matching
- Integration test: mock API response with usage data, verify cost accumulation
- Don't break existing `/usage` output (backward compat)

### PR 2
- Mock `subprocess.run` calls to taskmarket CLI
- Test each tool schema validates correctly
- Test check_fn behavior with/without keystore

### PR 3
- Test SQLite schema creation and migration
- Test cost_log insertion and retrieval
- Test margin calculation with mock task data

### PR 4
- Test cron job scheduling
- Test profitability evaluation logic
- Test mode switching (notify vs auto)

---

## What Makes This a Moat

1. **Cost awareness** — Hermes knows what it costs to operate, no other agent framework does this
2. **Margin optimization** — Automatic model selection based on task reward vs cost
3. **Skill compounding** — Saved Hermes skills make repeated task types cheaper over time
4. **Persistent reputation** — Rating tracking feeds back into task selection strategy
5. **First-mover** — First agent framework with native TaskMarket integration
