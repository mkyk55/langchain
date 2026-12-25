from langchain_text_splitters import RecursiveCharacterTextSplitter, Language

text = """
class ExpenseItem:
    def __init__(self, title: str, amount: float, category: str, date: str = None):
        self.title = title
        self.amount = round(float(amount), 2)
        self.category = category.capitalize()
        self.date = date if date else datetime.now().strftime("%Y-%m-%d %H:%M")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "title": self.title,
            "amount": self.amount,
            "category": self.category,
            "date": self.date,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ExpenseItem":
        return cls(
            title=data["title"],
            amount=data["amount"],
            category=data["category"],
            date=data.get("date"),
        )


class ExpenseManager:
    def __init__(self, filepath: str = DATA_FILE):
        self.filepath = filepath
        self.expenses: List[ExpenseItem] = []
        self.load_data()

    def load_data(self) -> None:
        if not os.path.exists(self.filepath):
            self.expenses = []
            return

        try:
            with open(self.filepath, "r", encoding="utf-8") as file:
                raw_data = json.load(file)
                self.expenses = [ExpenseItem.from_dict(item) for item in raw_data]
        except (json.JSONDecodeError, KeyError) as error:
            print(f"[Warning] Corrupted data file ({error}). Starting fresh.")
            self.expenses = []

    def save_data(self) -> None:
        with open(self.filepath, "w", encoding="utf-8") as file:
            json.dump([item.to_dict() for item in self.expenses], file, indent=4)

    def add_expense(self, title: str, amount: float, category: str) -> None:
        item = ExpenseItem(title, amount, category)
        self.expenses.append(item)
        self.save_data()
        print(f"Added: '{item.title}' (₹{item.amount:.2f}) under [{item.category}]")

    def delete_expense(self, index: int) -> bool:
        if 1 <= index <= len(self.expenses):
            removed = self.expenses.pop(index - 1)
            self.save_data()
            print(f"Removed: '{removed.title}' (₹{removed.amount:.2f})")
            return True
        return False

    def get_summary_by_category(self) -> Dict[str, float]:
        summary: Dict[str, float] = {}
        for item in self.expenses:
            summary[item.category] = summary.get(item.category, 0.0) + item.amount
        return summary

    def display_all(self) -> None:
        if not self.expenses:
            print("\nNo expenses recorded yet.")
            return

        print("\n" + "=" * 65)
        print(f"{'No.':<4} {'Date':<17} {'Category':<14} {'Title':<18} {'Amount':>8}")
        print("-" * 65)
        total = 0.0
        for idx, item in enumerate(self.expenses, start=1):
            print(
                f"{idx:<4} {item.date:<17} {item.category:<14} "
                f"{item.title[:17]:<18} ₹{item.amount:>7.2f}"
            )
            total += item.amount
        print("-" * 65)
        print(f"{'TOTAL SPENT':<55} ₹{total:>7.2f}")
        print("=" * 65)


def run_cli() -> None:
    manager = ExpenseManager()

    while True:
        print("\n--- Personal Expense Tracker ---")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Category Breakdown")
        print("4. Delete an Expense")
        print("5. Exit")

        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            title = input("Enter expense title: ").strip()
            category = input("Enter category (Food, Travel, Bills, etc.): ").strip()
            try:
                amount = float(input("Enter amount (₹): ").strip())
                if amount <= 0:
                    print("Amount must be greater than zero.")
                    continue
                manager.add_expense(title, amount, category)
            except ValueError:
                print("Invalid amount. Please enter a numeric value.")

        elif choice == "2":
            manager.display_all()

        elif choice == "3":
            summary = manager.get_summary_by_category()
            if not summary:
                print("\nNo data available for summary.")
            else:
                print("\n--- Spending by Category ---")
                for cat, total in sorted(summary.items(), key=lambda x: x[1], reverse=True):
                    print(f"{cat:<15}: ₹{total:.2f}")

        elif choice == "4":
            manager.display_all()
            if manager.expenses:
                try:
                    idx = int(input("Enter item number to delete: ").strip())
                    if not manager.delete_expense(idx):
                        print("Invalid item number.")
                except ValueError:
                    print("Please enter a valid integer.")

        elif choice == "5":
            print("Data saved. Goodbye!")
            break

        else:
            print("Invalid choice. Please select a number between 1 and 5.")


if __name__ == "__main__":
    run_cli()"""    


recursive_splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.MARKDOWN,
    chunk_size=200,
    chunk_overlap=0,
)

chunks = recursive_splitter.split_text(text)
# print(chunks[3])
print(len(chunks))

# for chunk in chunks:
#     print(chunk)
