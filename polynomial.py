def format_number(value):
    """
    Return whole numbers without an unnecessary decimal point.
    For example, 6.0 becomes '6'.
    """
    if isinstance(value, float) and value.is_integer():
        return str(int(value))

    return str(value)


def format_polynomial_term(coefficient, power):
    """
    Format a polynomial term in a readable mathematical form.
    """
    coefficient_text = format_number(coefficient)

    if power == 0:
        return coefficient_text

    if power == 1:
        return f"{coefficient_text}x"

    return f"{coefficient_text}x^{format_number(power)}"


def main():
    print("Polynomial Derivative Calculator")
    print("-" * 32)

    try:
        coefficient = float(
            input("Enter the coefficient of x: ")
        )

        power = float(
            input("Enter the power to raise x: ")
        )

        x_coordinate = float(
            input(
                "Enter the x-coordinate of the point where you "
                "would like to calculate the gradient: "
            )
        )

        # Apply the power rule:
        # d/dx(ax^n) = anx^(n - 1)
        derivative_coefficient = coefficient * power
        derivative_power = power - 1

        # Evaluate the derivative at the selected x-coordinate.
        if power == 0:
            # The derivative of a constant is zero.
            derivative_coefficient = 0
            derivative_power = 0
            gradient = 0
        else:
            gradient = (
                derivative_coefficient
                * x_coordinate ** derivative_power
            )

        original_term = format_polynomial_term(
            coefficient,
            power
        )

        derivative_term = format_polynomial_term(
            derivative_coefficient,
            derivative_power
        )

        print()
        print(
            f"The derivative of the polynomial "
            f"{original_term} is {derivative_term}."
        )

        print(
            f"The gradient at the point "
            f"x = {format_number(x_coordinate)} is "
            f"{format_number(gradient)}."
        )

    except ValueError:
        print(
            "\nInvalid input. Please enter numerical values only."
        )

    except ZeroDivisionError:
        print(
            "\nThe derivative could not be evaluated at that point."
        )


if __name__ == "__main__":
    main()