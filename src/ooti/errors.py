"""Exceptions raised by the OOTI SDK facade."""

from __future__ import annotations


class OotiError(Exception):
    """Base class for all errors raised by the SDK facade."""


class AuthenticationError(OotiError):
    """Raised when login or token refresh fails.

    Carries the HTTP status code returned by the auth endpoint when available.
    """

    def __init__(self, message: str, *, status_code: int | None = None) -> None:
        super().__init__(message)
        self.status_code = status_code


class NotConnectedError(OotiError):
    """Raised when an authenticated call is attempted before ``connect()``."""
