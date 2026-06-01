cost_state = {
    "total": 0.0,
    "breakdown": {}
}

def add_cost(label: str, amount: float):
    global cost_state

    amount = float(amount)

    cost_state["total"] += amount

    cost_state["breakdown"][label] = (
        cost_state["breakdown"].get(label, 0) + amount
    )

    print(
        f"[COST] {label}: ${amount:.5f} | TOTAL: ${cost_state['total']:.5f}"
    )


def get_total_cost():
    return cost_state["total"]