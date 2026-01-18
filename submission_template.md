# AI Code Review Assignment (Python)

## Candidate
- Name: Lawal Abdulrasheed
- Approximate time spent: ~75 minutes

---

# Task 1 — Average Order Value

## 1) Code Review Findings
### Critical bugs
- The function divides by the total number of orders instead of the number of non-cancelled orders.
- This leads to an incorrect average.

### Edge cases & risks
- If the list is empty, the function will raise a division by zero error.
- If all orders are cancelled, it will also divide by zero.
- The code assumes every order has `status` and `amount` keys.

### Code quality / design issues
- Variable naming is fine, but the logic does not fully match the intent.
- No defensive checks are in place.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Count only non-cancelled orders.
- Avoid division by zero.
- Safely access dictionary values.

### Corrected code
See `correct_task1.py`

> Note: The original AI-generated code is preserved in `task1.py`.

### Testing Considerations
I would test with:
- An empty list
- A list where all orders are cancelled
- A mix of cancelled and non-cancelled orders
- Orders missing `status` or `amount`

These cases help confirm the function is safe and accurate.

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates average order value by summing the amounts of all non-cancelled orders and dividing by the number of orders. It correctly excludes cancelled orders from the calculation.

### Issues in original explanation
- Cancelled orders are excluded from the total, but not from the count.
- The explanation does not match the actual behavior of the code.

### Rewritten explanation
- This function calculates the average value of non-cancelled orders.
- It sums the amounts of valid orders and divides by the number of those orders.
- If there are no valid orders, it returns `0.0`.

## 4) Final Judgment
- Decision: Request Changes
- Justification: The original code gives wrong results and can crash.
- Confidence & unknowns: Confident after fix. Assumes order data follows a simple structure.

---

# Task 2 — Count Valid Emails

## 1) Code Review Findings
### Critical bugs
- Any string containing `@` is counted as valid, even if it is not an email.

### Edge cases & risks
- The function crashes if the list contains non-string values like `None` or numbers.
- Empty strings and invalid formats are counted as valid.

### Code quality / design issues
- Validation logic is too weak for its stated purpose.
- Explanation overstates what the code actually does.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Check that each item is a string.
- Trim whitespace.
- Ensure there is exactly one `@` with non-empty local and domain parts.

### Corrected code
See `correct_task2.py`

> Note: The original AI-generated code is preserved in `task2.py`.

### Testing Considerations
I would test with:
- Valid email addresses
- Strings like `"@"`, `"abc@"`, `"@test"`
- Non-string values such as `None` and integers
- An empty list

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function counts the number of valid email addresses in the input list. It safely ignores invalid entries and handles empty input correctly.

### Issues in original explanation
- The original code does not safely ignore invalid entries.
- It does not properly validate emails.

### Rewritten explanation
- This function counts email-like strings in a list.
- It ignores non-string values.
- An email is considered valid if it has one `@` with text on both sides.

## 4) Final Judgment
- Decision: Request Changes
- Justification: The original logic is misleading and unsafe.
- Confidence & unknowns: Confident for basic validation, not full RFC compliance.

---

# Task 3 — Aggregate Valid Measurements

## 1) Code Review Findings
### Critical bugs
- The function divides by the total length of the list instead of valid values only.

### Edge cases & risks
- Division by zero if all values are `None` or invalid.
- `float(v)` can raise errors for non-numeric inputs.

### Code quality / design issues
- Logic does not match the explanation.
- No error handling around type conversion.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Count only valid numeric values.
- Ignore `None` and non-numeric inputs.
- Prevent division by zero.

### Corrected code
See `correct_task3.py`

> Note: The original AI-generated code is preserved in `task3.py`.

### Testing Considerations
I would test with:
- All `None` values
- Mixed numeric and non-numeric inputs
- Empty list
- Valid numeric-only input

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates the average of valid measurements by ignoring missing values (None) and averaging the remaining values. It safely handles mixed input types and ensures an accurate average.

### Issues in original explanation
- The original code does not safely handle mixed input types.
- The denominator is incorrect.

### Rewritten explanation
- This function calculates the average of valid numeric values.
- It skips `None` and values that cannot be converted to numbers.
- If no valid values exist, it returns `0.0`.

## 4) Final Judgment
- Decision: Request Changes
- Justification: The original code gives wrong results and can crash.
- Confidence & unknowns: Confident after fix; behavior is well-defined.
