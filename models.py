from dataclasses import dataclass, field
from datetime import datetime, timezone

CATEGORIES = ('utilities', 'entertainment', 'school_fees', 'shopping', 'healthcare')

@dataclass
class User:
    age: int
    gender: str
    total_income: float
    expenses: dict = field(default_factory=dict)
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self):
        if isinstance(self.age, bool) or not 18 <= self.age <= 120:
            raise ValueError('Age must be between 18 and 120.')
        if self.gender not in ('Female', 'Male', 'Non-binary', 'Prefer not to say', 'Self-describe'):
            raise ValueError('Select a valid gender.')
        if not 0 <= self.total_income <= 1_000_000_000:
            raise ValueError('Income must be between 0 and 1 billion.')
        if set(self.expenses) != set(CATEGORIES):
            raise ValueError('All expense categories must be supplied.')
        if any(not 0 <= v <= 1_000_000_000 for v in self.expenses.values()):
            raise ValueError('Expense amounts must be nonnegative and at most 1 billion.')

    def to_document(self):
        return {'age': self.age, 'gender': self.gender, 'total_income': self.total_income,
                'expenses': self.expenses, 'created_at': self.created_at}

    def to_row(self):
        return {'age': self.age, 'gender': self.gender, 'total_income': self.total_income,
                **{f'expense_{k}': self.expenses[k] for k in CATEGORIES},
                'created_at': self.created_at.isoformat()}
