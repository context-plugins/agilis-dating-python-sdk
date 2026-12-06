from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ButtonPreset(str, Enum):
    """The words on the offer's button in the Agilis apps and web app: ``claim_offer`` (Claim Offer, the default when
    omitted or empty), ``visit_website`` (Visit our website), ``install_app`` (Install our app), ``book_now`` (Book
    now), ``get_directions`` (Get directions) or ``custom`` (your own words, in ``button_text``). Ready-made texts are
    shown in each member's app language. Whatever the text, the button opens your ``url``. Any other value: ``E14``.
    Example: ``"book_now"``"""

    CLAIM_OFFER = "claim_offer"
    VISIT_WEBSITE = "visit_website"
    INSTALL_APP = "install_app"
    BOOK_NOW = "book_now"
    GET_DIRECTIONS = "get_directions"
    CUSTOM = "custom"

    __str__ = str.__str__


ButtonPresetOrStr: TypeAlias = Annotated[ButtonPreset | str, open_enum_validator(ButtonPreset)]
