from dataclasses import dataclass
from automation.core.config import Settings, load_settings

@dataclass(frozen=True)
class Container:
    settings: Settings

def build_container() -> Container:
    return Container(settings=load_settings())
