def run_tree(nodes):
    current = "START"
    answers = {}

    while current:
        node = nodes[current]
        node_type = node["type"]

        print("\n" + node["text"])

        if node_type == "start":
            current = next_node(nodes, node)

        elif node_type == "question":
            options = node["options"].split("|")

            for i, option in enumerate(options, 1):
                print(f"{i}. {option}")

            choice = get_valid_choice(len(options))
            answers[current] = options[choice - 1]

            current = next_node(nodes, node)

        elif node_type == "decision":
            current = evaluate_decision(node["options"], answers)

        elif node_type in ["reflection", "bridge", "summary"]:
            input("\nPress Enter to continue...")
            current = next_node(nodes, node)

        elif node_type == "end":
            print("\nSession complete.")
            break


def next_node(nodes, node):
    # Use target first if present
    if node["target"].strip():
        return node["target"].strip()

    # Otherwise follow parent-child chain
    for node_id, child in nodes.items():
        if child["parentId"] == node["id"]:
            return node_id

    return None


def evaluate_decision(rule_string, answers):
    rules = rule_string.split(";")
    last_answer = list(answers.values())[-1]

    for rule in rules:
        condition, target = rule.split(":")
        values = condition.replace("answer=", "").split("|")

        if last_answer in values:
            return target.strip()

    return None


def get_valid_choice(max_choice):
    while True:
        try:
            choice = int(input(f"\nSelect an option (1-{max_choice}): "))
            if 1 <= choice <= max_choice:
                return choice
            else:
                print("Enter a valid number.")
        except ValueError:
            print("Please enter numbers only.")