"""Errors raised by the SDK."""


class AirframeError(Exception):
    """Base class for all SDK errors."""


class ManifestError(AirframeError):
    """airframe.toml is missing or not valid."""


class OperationError(AirframeError):
    """The plugin or one of its operations cannot be found or loaded."""


class PermissionDenied(AirframeError):
    """The plugin used a permission that airframe.toml does not declare."""
