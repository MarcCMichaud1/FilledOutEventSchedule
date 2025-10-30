import sympy as sp
from latex2sympy2 import latex2sympy


def validate_sequence_limit():
    # Get user input
    sequence_latex = input(
        "Enter the sequence in LaTeX format (e.g., '\\frac{1}{n}'): ")
    proposed_limit = input(
        "Enter the proposed limit (number, 'infinity', or 'does not converge'): ")

    try:
        # Parse LaTeX input into a SymPy expression
        n = sp.symbols('n', integer=True, positive=True)
        sequence = latex2sympy(sequence_latex).subs('n', n)

        # Check if the proposed limit is a number
        if proposed_limit.replace('.', '', 1).replace('-', '', 1).isdigit():
            proposed_limit = sp.sympify(proposed_limit)
            limit = sp.limit(sequence, n, sp.oo)

            # Check if the limit exists and is equal to the proposed limit
            if sp.simplify(limit) == proposed_limit:
                print("The proposed limit is correct.")
                epsilon = sp.symbols('epsilon', positive=True)
                try:
                    inequality = sp.Abs(sequence - proposed_limit) < epsilon
                    N_expr = sp.solve_univariate_inequality(
                        inequality, n, relational=False)
                    print(
                        f"A valid symbolic expression for N is: ${sp.latex(N_expr)}$")
                except Exception as e:
                    print(
                        f"Failed to find a valid symbolic integer N: {str(e)}. The sequence might be too complex.")
            else:
                print(
                    f"The proposed limit is incorrect. Computed limit: {limit}")

        # Check if the proposed limit is 'infinity'
        elif proposed_limit.lower() == 'infinity':
            limit = sp.limit(sequence, n, sp.oo)
            if limit == sp.oo:
                print("The proposed limit is correct.")
            else:
                print(
                    f"The proposed limit is incorrect. Computed limit: {limit}")

        # Check if the proposed limit is 'does not converge'
        elif proposed_limit.lower() == 'does not converge':
            limit = sp.limit(sequence, n, sp.oo)
            if limit is sp.nan or limit is None:
                print("The proposed limit is correct.")
            else:
                print(
                    f"The proposed limit is incorrect. Computed limit: {limit}")

        else:
            print(
                "Invalid proposed limit. Please enter a number, 'infinity', or 'does not converge'.")

    except Exception as e:
        print(f"Error: {str(e)}")


if __name__ == "__main__":
    validate_sequence_limit()
