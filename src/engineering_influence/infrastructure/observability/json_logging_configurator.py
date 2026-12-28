# Made with ❤️ by [Vibey](https://the-vibey-project.github.io/vibey/), Developed by [Adam Matthew Steinberger](https://vibewithadam.matthewsteinberger.com/) ([@adammatthewsteinberger](https://github.com/adammatthewsteinberger/)).
"""Structured JSON logging with secret masking and correlation ids."""

import logging
import sys
from typing import TextIO

from vibey.infrastructure.bootstrap.services.correlation_filter import CorrelationFilter
from vibey.infrastructure.bootstrap.services.json_log_formatter import JsonLogFormatter
from vibey.infrastructure.bootstrap.services.masking import Masking
from vibey.infrastructure.bootstrap.services.noise import Noise

from engineering_influence.infrastructure.observability.interfaces.json_logging_configurator_interface import (
    JsonLoggingConfiguratorInterface,
)

_MARKER = "_engineering_influence_json"
_SECRET_FIELDS = ("x-api-key", "ei_api_keys", "webhook_secret", "signature", "secret")


class JsonLoggingConfigurator(JsonLoggingConfiguratorInterface):
    """Replace the root handlers with one JSON handler; safe to call more than once."""

    def __init__(self, level: int | str = "INFO", stream: TextIO | None = None) -> None:
        """Remember the log level and the stream the JSON lines go to."""
        self._level = level
        self._stream = stream

    def configure(self) -> None:
        """Install the handler.

        Masking is by field name, so a secret interpolated into a message string is
        not caught: pass values as ``extra`` fields, never in the message text.
        """
        root = logging.getLogger()
        for handler in list(root.handlers):
            if getattr(handler, _MARKER, False):
                root.removeHandler(handler)
        handler = logging.StreamHandler(self._stream or sys.stderr)
        handler.setFormatter(JsonLogFormatter())
        handler.addFilter(CorrelationFilter())
        setattr(handler, _MARKER, True)
        root.addHandler(handler)
        root.setLevel(self._level)
        Masking.register_secret_keys(*_SECRET_FIELDS)
        # The request middleware logs each request once; uvicorn's access log would repeat it.
        Noise.silence_noisy_loggers("uvicorn.access")
