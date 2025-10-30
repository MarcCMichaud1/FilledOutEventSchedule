import sympy as sp
from latex2sympy2 import latex2sympy
from sympy import Symbol, Limit, S


def parse_sequence_latex(latex_input):
    try:
        expr = latex2sympy(latex_input)
        return expr
    except Exception as e:
        raise ValueError(f"Could not parse LaTeX input. Error: {e}")


def parse_limit_input(limit_input):
    limit_input = limit_input.strip().lower()
    if limit_input == "infinity":
        return sp.oo
    elif limit_input == "-infinity":
        return -sp.oo
    elif limit_input == "does not converge":
        return "does_not_converge"
    else:
        try:
            return sp.sympify(limit_input)
        except Exception as e:
            raise ValueError(f"Could not parse limit input. Error: {e}")


def is_limit_correct(seq_expr, limit_candidate, n):
    try:
        actual_limit = sp.limit(seq_expr, n, sp.oo)
        if limit_candidate == "does_not_converge":
            if actual_limit in [sp.oo, -sp.oo] or actual_limit is S.NaN:
                return True, actual_limit
            else:
                return False, actual_limit
        else:
            return sp.simplify(actual_limit - limit_candidate) == 0, actual_limit
    except Exception as e:
        raise ValueError(
            f"Could not compute the limit of the sequence. Error: {e}")


def find_symbolic_N(seq_expr, limit_value, n):
    epsilon = sp.Symbol('epsilon', positive=True)
    try:
        inequality = sp.Abs(seq_expr - limit_value) < epsilon
        solution = sp.solve(inequality, n)
        if not solution:
            return None
        # Extract lower bound from solution set
        if isinstance(solution, list):
            bound = solution[0]
        else:
            bound = solution
        N_expr = sp.ceiling(bound)
        return N_expr
    except Exception:
        return None


def main():
    print("=== Sequence Limit Verifier ===")
    try:
        latex_input = input("Enter a sequence in LaTeX (e.g. \\frac{1}{n}): ")
        limit_input = input(
            "Enter the proposed limit (number, 'infinity', or 'does not converge'): ")

        n = sp.Symbol('n', integer=True, positive=True)
        seq_expr = parse_sequence_latex(latex_input)
        limit_candidate = parse_limit_input(limit_input)

        correct, actual_limit = is_limit_correct(seq_expr, limit_candidate, n)

        if correct:
            print("✅ The proposed limit is correct.")
            if isinstance(limit_candidate, (int, float, sp.Basic)):
                N_expr = find_symbolic_N(seq_expr, limit_candidate, n)
                if N_expr is not None:
                    print(
                        f"A valid symbolic integer N(ε) satisfying the definition is:")
                    print(f"N(ε) = ${sp.latex(N_expr)}$")
                else:
                    print(
                        "⚠️ The sequence is valid but too complex to find a symbolic N(ε).")
        else:
            print("❌ The proposed limit is incorrect.")
            print(f"The actual limit is: {actual_limit}")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
