# AI Code Review Assignment (Python)

## Candidate
- Name: Aneliya Abdimalik
- Approximate time spent: 45 minutes

---

# Task 1 — Average Order Value

## 1) Code Review Findings
### Critical bugs
- Uses total order count (including cancelled) as denominator, producing incorrect averages.
- Can raise `ZeroDivisionError` when `orders` is empty or all orders are cancelled.

### Edge cases & risks
- `order["status"]` / `order["amount"]` can raise `KeyError` for incomplete records.
- Non-numeric amounts or non-dict items will raise `TypeError`.

### Code quality / design issues
- No clear handling for missing/invalid data; implicit exceptions leak to callers.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Count only non-cancelled orders with numeric amounts.
- Skip invalid records and prevent divide-by-zero by returning `0.0` when no valid orders.

### Corrected code
See `correct_task1.py`

> Note: The original AI-generated code is preserved in `task1.py`.

 ### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?
- Empty list and all-cancelled orders to confirm `0.0` and no division error.
- Mix of cancelled and non-cancelled to confirm denominator matches included orders.
- Records with missing keys, non-dict items, or non-numeric amounts to ensure they are safely skipped.


## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates average order value by summing the amounts of all non-cancelled orders and dividing by the number of orders. It correctly excludes cancelled orders from the calculation.

### Issues in original explanation
- It claims the divisor is the number of non-cancelled orders, but the code divides by total orders.
- It omits failure modes (missing keys, invalid amounts, empty input).

### Rewritten explanation
- This function sums the numeric `amount` values for non-cancelled orders and divides by the count of those valid orders. It skips non-dict or malformed records and returns `0.0` when there are no valid, non-cancelled orders.

## 4) Final Judgment
- Decision: Request Changes
- Justification: Incorrect denominator and potential runtime errors make the current implementation unreliable for production use.
- Confidence & unknowns: High confidence in identified issues; assumed that skipping invalid records is acceptable for this utility.

---

# Task 2 — Count Valid Emails

## 1) Code Review Findings
### Critical bugs
- Treats any value containing `@` as valid; many invalid emails are counted.
- Raises `TypeError` if any list element is not a string (e.g., `None`).

### Edge cases & risks
- Strings with whitespace or multiple `@` are misclassified as valid.
- Empty strings or missing local/domain parts are counted incorrectly.

### Code quality / design issues
- Validation is overly permissive and undocumented.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Accept only strings with exactly one `@`, non-empty local/domain parts, and no spaces.
- Ignore non-string entries safely.

### Corrected code
See `correct_task2.py`

> Note: The original AI-generated code is preserved in `task2.py`. 


### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?
- Non-string inputs (`None`, numbers, objects) to confirm they are ignored without errors.
- Valid emails (`a@b.com`, `x@y`) to ensure they count correctly.
- Invalid formats (missing local/domain, multiple `@`, whitespace) to ensure they are rejected.

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function counts the number of valid email addresses in the input list. It safely ignores invalid entries and handles empty input correctly.

### Issues in original explanation
- The code does not “safely ignore invalid entries”; it crashes on non-strings and over-counts invalid formats.

### Rewritten explanation
- This function counts entries that are strings containing exactly one `@` with non-empty local and domain parts and no spaces. Non-string or malformed entries are ignored.

## 4) Final Judgment
- Decision: Request Changes
- Justification: The current validator is too permissive and can throw errors on mixed-type input.
- Confidence & unknowns: High confidence; email validation requirements beyond basic structure are out of scope here.

---

# Task 3 — Aggregate Valid Measurements

## 1) Code Review Findings
### Critical bugs
- Uses total list length as denominator, so `None` entries skew the average.
- Can raise `ZeroDivisionError` when all values are `None` or invalid.
- `float(v)` can raise for non-numeric strings or types.

### Edge cases & risks
- Boolean values are treated as numbers (`True` -> `1.0`) unintentionally.
- Mixed types can cause exceptions or incorrect averages.

### Code quality / design issues
- No clear contract for how invalid values are handled.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Count only values that can be converted to numbers.
- Skip `None`, non-numeric values, and booleans; return `None` when no valid measurements exist.

### Corrected code
See `correct_task3.py`

> Note: The original AI-generated code is preserved in `task3.py`.

### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?
- Lists with `None`, invalid strings, and valid numeric strings to verify filtering behavior.
- All-invalid inputs to confirm `None` is returned and no exception is raised.
- Mixed numeric types (ints, floats) to ensure correct averaging.


## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates the average of valid measurements by ignoring missing values (None) and averaging the remaining values. It safely handles mixed input types and ensures an accurate average

### Issues in original explanation
- The code does not handle mixed input types safely; it can raise exceptions.
- It divides by the total input length, not the count of valid values.

### Rewritten explanation
- This function averages only values that can be converted to numbers, skipping `None`, booleans, and non-numeric entries. If there are no valid measurements, it returns `None` instead of raising an error.

## 4) Final Judgment
- Decision: Request Changes
- Justification: Incorrect denominator and potential exceptions make the current result unreliable.
- Confidence & unknowns: High confidence; assumption that returning `None` on no valid data is acceptable.
