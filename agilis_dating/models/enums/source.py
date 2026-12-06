from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Source(str, Enum):
    """What caused the change: your API key, the MCP server, the Ad Portal, Agilis, or the system (a scheduled start or
    end)."""

    API = "api"
    MCP = "mcp"
    AD_PORTAL = "ad_portal"
    AGILIS = "agilis"
    SYSTEM = "system"

    __str__ = str.__str__


SourceOrStr: TypeAlias = Annotated[Source | str, open_enum_validator(Source)]
