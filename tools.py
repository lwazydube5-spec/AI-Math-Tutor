"""
Custom tools for the High School Math Tutor Agent.
Each tool is a focused capability the agent can invoke during reasoning.
"""

import math
from strands import tool

@tool
def solve_quadratic(a: float, b: float, c: float) -> str:
    """
    Solve a quadratic equation of the form ax² + bx + c = 0
    using the quadratic formula. Returns both real and complex roots.

    Args:
        a (float): Coefficient of x²
        b (float): Coefficient of x
        c (float): Constant term

    Returns:
        str: Step-by-step solution showing discriminant and roots
    """
    if a == 0:
        if b == 0:
            return "Not a valid equation (both a and b are 0)."
        x = -c / b
        return f"Linear equation (a=0): x = {x}"

    discriminant = b**2 - 4 * a * c
    steps = [
        f"Equation: {a}x² + {b}x + {c} = 0",
        f"Discriminant: Δ = b² - 4ac = ({b})² - 4({a})({c}) = {discriminant}",
    ]

    if discriminant > 0:
        x1 = (-b + math.sqrt(discriminant)) / (2 * a)
        x2 = (-b - math.sqrt(discriminant)) / (2 * a)
        steps.append(f"Δ > 0 → Two real roots")
        steps.append(f"x₁ = (-{b} + √{discriminant}) / (2×{a}) = {round(x1, 6)}")
        steps.append(f"x₂ = (-{b} - √{discriminant}) / (2×{a}) = {round(x2, 6)}")
    elif discriminant == 0:
        x = -b / (2 * a)
        steps.append(f"Δ = 0 → One repeated root")
        steps.append(f"x = -{b} / (2×{a}) = {round(x, 6)}")
    else:
        real_part = -b / (2 * a)
        imag_part = math.sqrt(-discriminant) / (2 * a)
        steps.append(f"Δ < 0 → Two complex (imaginary) roots")
        steps.append(f"x₁ = {round(real_part, 6)} + {round(imag_part, 6)}i")
        steps.append(f"x₂ = {round(real_part, 6)} - {round(imag_part, 6)}i")

    return "\n".join(steps)


@tool
def trig_values(angle_degrees: float) -> str:
    """
    Calculate the six trigonometric ratios for a given angle in degrees.
    Useful for Grade 10-12 trig problems.

    Args:
        angle_degrees (float): Angle measured in degrees

    Returns:
        str: sin, cos, tan, cosec, sec, cot values rounded to 6 decimal places
    """
    rad = math.radians(angle_degrees)
    sin_v = round(math.sin(rad), 6)
    cos_v = round(math.cos(rad), 6)

    results = [
        f"Angle: {angle_degrees}° = {round(rad, 6)} radians",
        f"sin({angle_degrees}°) = {sin_v}",
        f"cos({angle_degrees}°) = {cos_v}",
    ]

    if abs(cos_v) < 1e-10:
        results.append(f"tan({angle_degrees}°) = undefined (cos = 0)")
        results.append(f"sec({angle_degrees}°) = undefined (cos = 0)")
    else:
        results.append(f"tan({angle_degrees}°) = {round(math.tan(rad), 6)}")
        results.append(f"sec({angle_degrees}°) = {round(1 / cos_v, 6)}")

    if abs(sin_v) < 1e-10:
        results.append(f"cosec({angle_degrees}°) = undefined (sin = 0)")
        results.append(f"cot({angle_degrees}°) = undefined (sin = 0)")
    else:
        results.append(f"cosec({angle_degrees}°) = {round(1 / sin_v, 6)}")
        if abs(cos_v) >= 1e-10:
            results.append(f"cot({angle_degrees}°) = {round(cos_v / sin_v, 6)}")

    return "\n".join(results)


@tool
def statistics_summary(numbers: str) -> str:
    """
    Compute descriptive statistics for a comma-separated list of numbers.
    Covers mean, median, mode, range, variance, and standard deviation.

    Args:
        numbers (str): Comma-separated numbers, e.g. "4, 7, 2, 9, 7, 3"

    Returns:
        str: Full statistical summary with step-by-step working
    """
    try:
        data = [float(x.strip()) for x in numbers.split(",")]
    except ValueError:
        return "Invalid input. Please provide comma-separated numbers, e.g. '4, 7, 2, 9'."

    n = len(data)
    if n == 0:
        return "Empty data set."

    sorted_data = sorted(data)
    mean = sum(data) / n

    if n % 2 == 0:
        median = (sorted_data[n // 2 - 1] + sorted_data[n // 2]) / 2
    else:
        median = sorted_data[n // 2]

    from collections import Counter
    freq = Counter(data)
    max_freq = max(freq.values())
    mode = [k for k, v in freq.items() if v == max_freq]
    mode_str = str(mode[0]) if len(mode) == 1 else f"{mode} (multimodal)"

    data_range = max(data) - min(data)
    variance = sum((x - mean) ** 2 for x in data) / n
    std_dev = math.sqrt(variance)

    lines = [
        f"Data set ({n} values): {sorted_data}",
        f"Sum: {sum(data)}",
        f"Mean: {round(mean, 4)}",
        f"Median: {median}",
        f"Mode: {mode_str} (frequency: {max_freq})",
        f"Range: {data_range}  (max {max(data)} - min {min(data)})",
        f"Variance (population): {round(variance, 4)}",
        f"Standard deviation: {round(std_dev, 4)}",
    ]
    return "\n".join(lines)


@tool
def check_student_answer(correct_answer: float, student_answer: float, tolerance: float = 0.01) -> str:
    """
    Check whether a student's numerical answer is correct within a tolerance.
    Provides encouraging feedback either way.

    Args:
        correct_answer (float): The correct numerical answer
        student_answer (float): The answer submitted by the student
        tolerance (float): Acceptable margin of error (default 0.01)

    Returns:
        str: Feedback message indicating correct/incorrect with explanation
    """
    diff = abs(correct_answer - student_answer)
    if diff <= tolerance:
        return (
            f"✅ Correct! Your answer {student_answer} matches the expected answer "
            f"{correct_answer} (within tolerance ±{tolerance}). Well done!"
        )
    else:
        pct_off = round((diff / abs(correct_answer)) * 100, 2) if correct_answer != 0 else "N/A"
        return (
            f"❌ Not quite. Your answer: {student_answer}. "
            f"Correct answer: {correct_answer}. "
            f"Difference: {round(diff, 6)} ({pct_off}% off). "
            f"Review your working — you're close, keep trying!"
        )


