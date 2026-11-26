import importlib as _importlib
import typing as _typing

if _typing.TYPE_CHECKING:
    from ._vocabulary import *  # noqa: F403
else:

    def __getattr__(name):
        vocabulary = _importlib.import_module("._vocabulary", __name__)
        if name in vocabulary.__all__:
            return getattr(vocabulary, name)
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
