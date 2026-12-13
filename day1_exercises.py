def grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

def count_down(n):
    while n >= 0:
        if (n == 0):
            print("liftoff!")
        else:
            print(n)
        n = n - 1    

def step(n, count):
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        count = count + 1
    return count

def even(xs):
    evens = []
    for x in xs:
        if x % 2 == 0:
            evens.append(x)
    return evens

def my_max(xs):
    best = xs[0]
    for x in xs:
        if x > best:
            best = x
    return best

def count_chars(s):
    counts = {}
    for ch in s:
        if ch in counts:
            counts[ch] = counts[ch] + 1
        else:
            counts[ch] = 1
    return counts

def most_common(s):
    counts = count_chars(s)
    best_ch = None
    best_n = -1
    for ch in counts:
        if counts[ch] > best_n:
            best_ch = ch
            best_n = counts[ch]
    return best_ch

def reverse(s):
    out = ""
    for ch in s:
        out = ch + out
    return out

print(my_max([3, 9, 2, 7]), my_max([-5, -2, -8]))
print(count_chars("banana"))
print(most_common("banana"), most_common("hello world"))
print(reverse("frontier"), reverse("racecar") == "racecar")

