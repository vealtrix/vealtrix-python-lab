# Vealtrix Python Lab 🧪

> What doesn't exist, I build.

## About this project

Vealtrix Python Lab is my personal learning space for exploring Python through practical exercises, real-world challenges and small experiments.

My goal is not just to learn syntax, but to understand how to think, design and build solutions through code.

## Learning progress

🟢 Practiced | 🟡 In progress | ⚪ Planned

| Topic | Status |
| --- | --- |
| Variables and data types | 🟢 Practiced |
| Conditional logic | 🟢 Practiced |
| Loops | 🟡 In progress |
| Functions | 🟢 Practiced |
| Data structures | 🟡 In progress |
| Object-oriented programming | ⚪ Planned |
| Error handling | 🟡 In progress |
| Testing and debugging | 🟢 Practiced |
| Refactoring and DRY principles | 🟢 Practiced |
| Mini projects | 🟡 In progress | progress |

## 🧪 Practical exercises

### 01 — Business Logic

#### Package Status

A practical exercise inspired by a real business need at EM Dance Academy: determining the status of a class package based on the number of remaining classes.

**Concepts applied:**

- Functions and return values
- Conditional logic
- Comparison operators
- Type hints
- Basic input validation
- Separation of business logic and execution

**Expected behavior:**

| Remaining classes | Status |
| --- | --- |
| More than 2 | Active |
| 1 or 2 | Running low |
| 0 | Completed |
| Negative value | Invalid value |

**Source code:** [package_status.py](./01_business_logic/package_status.py)

**Run the exercise:**

```bash
python 01_business_logic/package_status.py
```

**Future improvements:**

**Unit testing:**

Implemented automated tests using Python's built-in unittest framework.

- Active package
- Low remaining classes
- Completed package
- Invalid negative values

**Test file:** [test_package_status.py](./01_business_logic/test_package_status.py)

**Run the tests:**

```bash
python -m unittest discover -s 01_business_logic -v
```

**Testing status:** Implemented — execution pending.

**Future improvements:**

- [ ] Extended input validation
- [x] Unit testing implementation
- [ ] Test execution and verification
- [ ] Integration with package expiration logic


---

## My approach

- Learn by building.
- Understand before implementing.
- Document mistakes and improvements.
- Apply knowledge to real-world problems.
- Write cleaner code with every iteration.

## Related projects

- [EM Dance Academy Manager](https://github.com/vealtrix/em-dance-academy-manager)
- [Vealtrix Home](https://github.com/vealtrix/vealtrix-home)

## Project status

🟣 Active learning — Work in progress.

---

Built by Evie Morales | VEALTRIX
