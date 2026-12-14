from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .catalog_item import CatalogItem, CatalogItemDict


class TwilioCatalog(SdkBaseModel):
    """twilio/catalog type lets recipients view list of catalog products, ask questions about products, order
    products."""

    model_config = ConfigDict(extra="forbid")

    title: Optional[str] = UNSET
    body: str
    subtitle: Optional[str] = UNSET
    id: Optional[str] = UNSET
    items: Optional[list[CatalogItem]] = UNSET
    dynamic_items: Optional[str] = UNSET


class TwilioCatalogDict(TypedDict):
    title: NotRequired[str]
    body: str
    subtitle: NotRequired[str]
    id: NotRequired[str]
    items: NotRequired[list[CatalogItemDict]]
    dynamic_items: NotRequired[str]
