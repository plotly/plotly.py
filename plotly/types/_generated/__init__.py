import importlib as _importlib
import typing as _typing

if _typing.TYPE_CHECKING:
    from ._graph_object_dicts import *  # noqa: F403
    from ._vocabulary import *  # noqa: F403
else:

    def __getattr__(name):
        for module_name in ("._vocabulary", "._graph_object_dicts"):
            module = _importlib.import_module(module_name, __name__)
            if name in module.__all__:
                return getattr(module, name)
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
