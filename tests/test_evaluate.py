from evaluate import Evaluator

evaluator = Evaluator(
    "dataset/sample_messages.csv",
    "output.csv"
)

evaluator.print_report()