from docassemble.base.util import DAList

__all__ = ['HeirList', 'ynu', 'heir_address']

class HeirList(DAList):
    """Its own class so the generic heir questions only match these four lists."""
    pass

def ynu(value):
    """Yes / No / Unknown for answers from yesnomaybe questions."""
    if value is None:
        return "Unknown"
    return "Yes" if value else "No"

def heir_address(item):
    if item.heir_address_unknown:
        return "Unknown"
    parts = [item.heir_address_street, item.heir_address_unit,
             item.heir_address_city, item.heir_address_state, item.heir_address_zip]
    return ", ".join(p for p in parts if p)
