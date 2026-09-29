from .model import solve_model


class Model:
    """
    Main PyMarOpt optimization model.
    """

    def __init__(self):
        pass

    def solve(self):
        self.solver_results = solve_model()

    def results(self):
        from .result import get_results
        return get_results()

    def plot(self):
        from .plotting import plot_results
        plot_results()