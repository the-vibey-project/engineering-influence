# Made with ❤️ by [Vibey](https://the-vibey-project.github.io/vibey/), Developed by [Adam Matthew Steinberger](https://vibewithadam.matthewsteinberger.com/) ([@adammatthewsteinberger](https://github.com/adammatthewsteinberger/)).
"""Correlation ids carried in a context variable."""

from contextlib import AbstractContextManager

from vibey.infrastructure.bootstrap.services.correlation_filter import CorrelationFilter

from engineering_influence.interfaces.correlation_interface import CorrelationInterface


class ContextVarCorrelation(CorrelationInterface):
    """Correlation that follows async tasks and, with copied context, worker threads."""

    def current(self) -> str | None:
        """Return the active id."""
        return CorrelationFilter.get_correlation_id()

    def scope(self, correlation_id: str | None) -> AbstractContextManager[str]:
        """Activate an id for the block; every log record inside carries it."""
        return CorrelationFilter.correlation_scope(correlation_id)
