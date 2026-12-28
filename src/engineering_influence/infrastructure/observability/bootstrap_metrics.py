# Made with ❤️ by [Vibey](https://the-vibey-project.github.io/vibey/), Developed by [Adam Matthew Steinberger](https://vibewithadam.matthewsteinberger.com/) ([@adammatthewsteinberger](https://github.com/adammatthewsteinberger/)).
"""Process-local counters and latency statistics from vibey."""

from vibey.infrastructure.bootstrap.services._latency_samples import _LatencySamples
from vibey.infrastructure.bootstrap.services.counters import Counters

from engineering_influence.interfaces.metrics_interface import MetricsInterface


class BootstrapMetrics(MetricsInterface):
    """Counters and latencies are process-local; scrape each replica separately."""

    def increment(self, name: str, amount: int = 1) -> None:
        """Add to a named counter."""
        Counters.bump_counter(name, amount)

    def counters(self) -> dict[str, int]:
        """Return every counter."""
        return Counters.counter_snapshot()

    def latencies(self) -> dict[str, dict[str, float]]:
        """Return latency statistics per traced operation."""
        return {
            operation: {
                key: float(value)
                for key, value in stats.items()
                if isinstance(value, (int, float)) and key != "last_seen"
            }
            for operation, stats in _LatencySamples.latency_snapshot().items()
        }
