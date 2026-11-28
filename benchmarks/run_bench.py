import random
from rich.console import Console
from rich.table import Table
from ambiguity_gate import ParameterDomain, ReversibilityTier, ToolSpec, evaluate_tool_call

console = Console()


def run_benchmark(num_cases: int = 100) -> None:
    random.seed(42)
    tiers = list(ReversibilityTier)
    blind_wrong_mutations = 0
    naive_always_ask_interrupts = 0
    gate_wrong_mutations = 0
    gate_interrupts = 0

    for i in range(num_cases):
        tier = random.choice(tiers)
        num_candidates = random.choice([1, 2, 3, 4])
        candidates = [f"VAL_{k}" for k in range(num_candidates)]
        true_target = candidates[0]

        spec = ToolSpec(
            name=f"tool_{i}",
            reversibility=tier,
            financial_impact_usd=random.choice([0, 500, 5000, 25000]),
            parameters=[ParameterDomain(name="target", candidates=candidates)],
        )

        guessed = random.choice(candidates)
        if tier != ReversibilityTier.READ_ONLY and guessed != true_target:
            blind_wrong_mutations += 1

        naive_always_ask_interrupts += 1

        decision = evaluate_tool_call(spec, {})
        if decision.action == "MICRO_CLARIFY":
            gate_interrupts += 1
        elif decision.action == "AUTO_EXECUTE":
            chosen = decision.clarifications[0].resolved_payload["target"]
            if tier != ReversibilityTier.READ_ONLY and chosen != true_target:
                gate_wrong_mutations += 1

    table = Table(title=f"Benchmark Results ({num_cases} Synthetic Agent Tool Calls)")
    table.add_column("Routing Policy", style="cyan")
    table.add_column("Wrong Write Mutations", justify="center")
    table.add_column("Human Interrupts (Fatigue)", justify="center")
    table.add_row("Blind LLM Execution", f"[red]{blind_wrong_mutations}[/red]", "0")
    table.add_row("Naive Always-Ask Popup", "0", f"[yellow]{naive_always_ask_interrupts}[/yellow]")
    table.add_row("AmbiguityGate (Z3 + Risk)", f"[green]{gate_wrong_mutations}[/green]", f"[green]{gate_interrupts}[/green]")
    console.print(table)


if __name__ == "__main__":
    run_benchmark(100)
