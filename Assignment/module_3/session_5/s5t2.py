# gym_manager.py

PLAN_FEES = {
    "Basic": 800,
    "Standard": 1200,
    "Premium": 1800,
}


class Member:
    def __init__(self, name, plan, months):
        clean_name = name.strip()
        clean_plan = plan.strip().capitalize()
        clean_months = int(months)

        if clean_plan not in PLAN_FEES:
            raise ValueError(f"Unknown plan '{plan}'. Choose Basic, Standard, or Premium.")
        if clean_months <= 0:
            raise ValueError("Months must be a positive integer.")

        self.name = clean_name
        self.plan = clean_plan
        self.months = clean_months
        self.monthly_fee = PLAN_FEES[clean_plan]

    def total_fee(self):
        return self.monthly_fee * self.months

    def renew(self, extra_months):
        add_months = int(extra_months)
        if add_months <= 0:
            raise ValueError("extra_months must be a positive integer.")
        self.months += add_months
        return self.months

    def summary(self):
        return (
            f"Name: {self.name} | Plan: {self.plan} | "
            f"Monthly Fee: ₹{self.monthly_fee} | Months: {self.months} | "
            f"Total Fee: ₹{self.total_fee()}"
        )


def main():
    m1 = Member("Aarav Sharma", "Basic", 3)
    m2 = Member("Meera Joshi", "Standard", 6)
    m3 = Member("Rohan Desai", "Premium", 12)
    m4 = Member("Diya Patel", "Basic", 1)
    m5 = Member("Kabir Mehta", "Premium", 6)

    members = [m1, m2, m3, m4, m5]
    idx = 0
    while idx < len(members):
        print(members[idx].summary())
        idx += 1

    print("\n--- Renewal Test ---")
    test_member = Member("Vikram Shah", "Standard", 3)
    print(f"{test_member.name} ({test_member.plan}, {test_member.months} months) -> Total Fee: ₹{test_member.total_fee()}")
    test_member.renew(2)
    print(f"After renew(2): {test_member.months} months -> New Total Fee: ₹{test_member.total_fee()}")


if __name__ == "__main__":
    main()