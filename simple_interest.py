def simple_interest(principal, rate, time):
    """
    Calculate simple interest.
    principal: the initial amount
    rate: annual interest rate (%)
    time: time period in years
    """
    return (principal * rate * time) / 100

# Example usage
p = 1000
r = 5
t = 2
si = simple_interest(p, r, t)
print(f"Simple Interest = {si}")
```

5. Scroll down → **Commit new file** → Click the green **Commit changes** button

---

## Step 3 — Open a Pull Request

1. Click the **"Pull requests"** tab
2. Click **"New pull request"**
3. Set: **base: main** ← **compare: feature/add-simple-interest**
4. Click **"Create pull request"**
5. Add a title like `"Add simple interest calculator"`
6. Click **"Create pull request"**

---

## Step 4 — Merge the Pull Request

1. Scroll down in the PR page
2. Click **"Merge pull request"**
3. Click **"Confirm merge"**

---

## Step 5 — Submit on Coursera

Copy your repo URL:
```
https://github.com/om22310858-cloud/Simple-Interest-Calculator
