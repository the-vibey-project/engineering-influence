# Made with ❤️ by [Vibey](https://the-vibey-project.github.io/vibey/), Developed by [Adam Matthew Steinberger](https://vibewithadam.matthewsteinberger.com/) ([@adammatthewsteinberger](https://github.com/adammatthewsteinberger/)).
"""Every vibey symbol this package depends on, checked against the installed vibey-engine.

vibey-engine has restarted its version line once (4.5.0 was removed from PyPI and 0.4.0
published) and moved every import path once (1.0 folded ``vibey_bootstrap`` into ``vibey``),
so the surface we use is listed here in one place. When an upgrade moves or
removes a symbol, this test names it, instead of an import failing somewhere at runtime.
Keep the list in step with the imports under src/ (static imports and `import_module` calls).
"""

from importlib import import_module
from operator import attrgetter

import pytest

CONTRACT: dict[str, tuple[str, ...]] = {
    "vibey.application.engine.contracts.human_gate_request": ("HumanGateRequest",),
    "vibey.application.engine.models.park": ("Park",),
    "vibey.application.engine.models.success": ("Success",),
    "vibey.application.engine.services.job_dispatcher": ("JobDispatcher",),
    "vibey.infrastructure.bootstrap.models.alert_severity": ("AlertSeverity",),
    "vibey.infrastructure.bootstrap.models.classification_result": ("ClassificationResult",),
    "vibey.infrastructure.bootstrap.models.configuration_error": ("ConfigurationError",),
    "vibey.infrastructure.bootstrap.models.zip_bomb_error": ("ZipBombError",),
    "vibey.infrastructure.bootstrap.services._latency_samples": (
        "_LatencySamples.latency_snapshot",
    ),
    "vibey.infrastructure.bootstrap.services.attachment_classifier": ("AttachmentClassifier",),
    "vibey.infrastructure.bootstrap.services.correlation_filter": (
        "CorrelationFilter",
        "CorrelationFilter.correlation_scope",
        "CorrelationFilter.get_correlation_id",
    ),
    "vibey.infrastructure.bootstrap.services.counters": (
        "Counters.bump_counter",
        "Counters.counter_snapshot",
    ),
    "vibey.infrastructure.bootstrap.services.decorators": (
        "Decorators.traced",
        "Decorators.traced_async",
    ),
    "vibey.infrastructure.bootstrap.services.dispatcher": (
        "Dispatcher.alert_dev_team",
        "Dispatcher.install_global_exception_hooks",
    ),
    "vibey.infrastructure.bootstrap.services.failclose": ("Failclose.require_env",),
    "vibey.infrastructure.bootstrap.services.fastapi_middleware": (
        "FastapiMiddleware.install_middleware",
    ),
    "vibey.infrastructure.bootstrap.services.heartbeat": ("Heartbeat.start_heartbeat",),
    "vibey.infrastructure.bootstrap.services.json_log_formatter": ("JsonLogFormatter",),
    "vibey.infrastructure.bootstrap.services.masking": ("Masking.register_secret_keys",),
    "vibey.infrastructure.bootstrap.services.noise": ("Noise.silence_noisy_loggers",),
    "vibey.infrastructure.bootstrap.services.path_safety": (
        "PathSafety.confine_to_root",
        "PathSafety.sanitize_path_segment",
    ),
    "vibey.infrastructure.bootstrap.services.security": ("Security.compare_secrets",),
    "vibey.infrastructure.bootstrap.services.token_bucket": ("TokenBucket",),
    "vibey.infrastructure.bootstrap.services.webhook_dedup": ("WebhookDedup",),
    "vibey.infrastructure.bootstrap.services.zip_safety": ("ZipSafety.enforce_zip_safety_limits",),
}


def provides(module: object, name: str) -> bool:
    """Whether a dotted name such as ``Counters.bump_counter`` can be read from the module."""
    try:
        attrgetter(name)(module)
    except AttributeError:
        return False
    return True


@pytest.mark.parametrize(("module", "names"), sorted(CONTRACT.items()))
def test_the_installed_vibey_engine_provides_every_symbol_we_use(
    module: str, names: tuple[str, ...]
) -> None:
    imported = import_module(module)
    missing = [name for name in names if not provides(imported, name)]
    assert not missing, f"{module} no longer provides {missing}"
