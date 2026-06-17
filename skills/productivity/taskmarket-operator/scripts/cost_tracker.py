#!/usr/bin/env python3
"""TaskMarket cost tracker — log tasks, estimate margins, show dashboard."""

import json
import sys
from pathlib import Path
from datetime import datetime, timezone

LOG_PATH = Path.home() / ".hermes" / "taskmarket" / "cost_log.jsonl"
LOG_PATH.parent.mkdir(parents=True, exist_ok=True)

# Pricing per 1M tokens (as of March 2026)
MODEL_PRICING = {
    "anthropic/claude-sonnet-4": {"input": 3.00, "output": 15.00},
    "anthropic/claude-opus-4": {"input": 15.00, "output": 75.00},
    "openai/gpt-4o": {"input": 2.50, "output": 10.00},
    "openai/gpt-4o-mini": {"input": 0.15, "output": 0.60},
    "deepseek/deepseek-chat": {"input": 0.27, "output": 1.10},
}

def estimate_cost(model: str, input_tokens: int, output_tokens: int) -> float:
    pricing = MODEL_PRICING.get(model, MODEL_PRICING["anthropic/claude-sonnet-4"])
    return (input_tokens * pricing["input"] + output_tokens * pricing["output"]) / 1_000_000

def log_task(task_id: str, reward_usdc: float, model: str = "anthropic/claude-sonnet-4",
             est_input: int = 10000, est_output: int = 3000, skills_used: list = None,
             notes: str = ""):
    est_cost = estimate_cost(model, est_input, est_output)
    entry = {
        "task_id": task_id,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "reward_usdc": reward_usdc,
        "model_used": model,
        "estimated_tokens": {"input": est_input, "output": est_output},
        "estimated_cost_usd": round(est_cost, 4),
        "actual_cost_usd": None,
        "margin_usd": round(reward_usdc - est_cost, 4),
        "margin_pct": round((reward_usdc - est_cost) / reward_usdc * 100, 1) if reward_usdc > 0 else 0,
        "skills_used": skills_used or [],
        "skill_saved": None,
        "rating_received": None,
        "notes": notes,
    }
    with open(LOG_PATH, "a") as f:
        f.write(json.dumps(entry) + "\n")
    print(f"✓ Logged task {task_id}: ${reward_usdc} reward, ~${est_cost:.4f} cost, ~{entry['margin_pct']}% margin")
    return entry

def dashboard():
    if not LOG_PATH.exists():
        print("No tasks logged yet.")
        return
    lines = LOG_PATH.read_text().strip().split("\n")
    tasks = [json.loads(l) for l in lines if l]
    if not tasks:
        print("No tasks logged yet.")
        return

    total_earned = sum(t["reward_usdc"] for t in tasks)
    total_est_cost = sum(t.get("estimated_cost_usd", 0) or 0 for t in tasks)
    total_actual = sum(t.get("actual_cost_usd", 0) or 0 for t in tasks)
    cost = total_actual if total_actual > 0 else total_est_cost
    margin = total_earned - cost
    margin_pct = (margin / total_earned * 100) if total_earned > 0 else 0

    # Skill frequency
    skill_counts = {}
    for t in tasks:
        for s in t.get("skills_used", []):
            skill_counts[s] = skill_counts.get(s, 0) + 1

    print(f"═══ TaskMarket Dashboard ═══")
    print(f"Tasks completed: {len(tasks)}")
    print(f"Total earned:    ${total_earned:.2f} USDC")
    print(f"Total cost:      ${cost:.4f} ({'actual' if total_actual > 0 else 'estimated'})")
    print(f"Net margin:      ${margin:.2f} ({margin_pct:.1f}%)")
    print(f"Avg per task:    ${total_earned/len(tasks):.2f} earned, ${cost/len(tasks):.4f} cost")
    if skill_counts:
        print(f"\nSkill usage:")
        for skill, count in sorted(skill_counts.items(), key=lambda x: -x[1]):
            print(f"  {skill}: {count}x")

def recommend_model(reward_usdc: float) -> str:
    if reward_usdc < 0.50:
        return "deepseek/deepseek-chat"
    elif reward_usdc < 2.00:
        return "openai/gpt-4o"
    elif reward_usdc < 10.00:
        return "anthropic/claude-sonnet-4"
    else:
        return "anthropic/claude-opus-4"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        dashboard()
    elif sys.argv[1] == "log":
        # Usage: cost_tracker.py log <task_id> <reward> [model] [notes]
        task_id = sys.argv[2]
        reward = float(sys.argv[3])
        model = sys.argv[4] if len(sys.argv) > 4 else recommend_model(reward)
        notes = sys.argv[5] if len(sys.argv) > 5 else ""
        log_task(task_id, reward, model, notes=notes)
    elif sys.argv[1] == "recommend":
        reward = float(sys.argv[2])
        model = recommend_model(reward)
        est = estimate_cost(model, 10000, 3000)
        margin = reward - est
        print(f"Reward: ${reward:.2f} → Model: {model} → Est cost: ${est:.4f} → Margin: ${margin:.4f} ({margin/reward*100:.0f}%)")
    elif sys.argv[1] == "dashboard":
        dashboard()
