#Day 6: Correlation and Regression Lines #2

import math

R2 = 0.4
sigma_p = 8
sigma_s = 4

# Convert R^2 to r
r = math.sqrt(R2)

# Slope of regression line of P on S
b = r * (sigma_p / sigma_s)

print(f"{b:.2f}")

#The mistake I made with correction:
# ✅ Step-by-step safety checklist (use this every time)

# Before using any regression formula, pause and ask:

# 1️⃣ Did they give me r or R²?

# If they say “correlation coefficient” → that’s r

# If they say “R²”, “coefficient of determination”, or explicitly write R² → take square root first

# ✋ Never plug R² directly into a regression formula.

# 2️⃣ Identify direction very clearly

# Ask yourself:

# “Which variable is being predicted?”

# “Regression of P on S” → P is Y, S is X

# Formula becomes:

# 𝑏
# =
# 𝑟
# 𝜎
# 𝑌
# 𝜎
# 𝑋
# b=r
# σ
# X
# 	​

# σ
# Y
# 	​

# 	​

# 3️⃣ Do a quick magnitude sanity check

# If 
# 𝜎
# 𝑌
# >
# 𝜎
# 𝑋
# σ
# Y
# 	​

# >σ
# X
# 	​

# , slope should be > r

# If 
# 𝜎
# 𝑌
# <
# 𝜎
# 𝑋
# σ
# Y
# 	​

# <σ
# X
# 	​

# , slope should be < r

# This quick check often exposes silent mistakes.

# 🧾 One-line memory rule (write this on your mental cheat sheet)

# Regression formulas use r, never R².
# If you see R², take √ first.

# 🎯 Final reassurance

# This is a very common error, even among strong students.
# The important thing is:

# your method choice was correct

# your interpretation just missed one word: “R²”