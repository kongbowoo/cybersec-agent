from graphlib import TopologicalSorter

def plan(tasks: dict[str, set[str]]) -> list[str]:
    unknown = set().union(*tasks.values()) - tasks.keys() if tasks else set()
    if unknown:
        raise ValueError("unknown dependency")
    return list(TopologicalSorter(tasks).static_order())

if __name__ == "__main__":
    print(plan({"collect":set(),"baseline":set(),
                "compare":{"collect","baseline"},"report":{"compare"}}))
