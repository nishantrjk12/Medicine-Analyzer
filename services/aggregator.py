from services.openfda_api import get_openfda_data
from services.db_api import get_local_data
from services.rapidapi_service import get_rapidapi_data

def get_complete_info(name):
    local = get_local_data(name)
    rapid = get_rapidapi_data(name)
    fda = get_openfda_data(name)

    uses = local.get("uses") if local else rapid.get("uses") or fda.get("uses")
    side = rapid.get("side_effects") or fda.get("side_effects")
    warn = rapid.get("warnings") or fda.get("warnings")

    if not uses and not side and not warn:
        return None

    return {
        "uses": uses or "Not found",
        "side_effects": side or "Not found",
        "warnings": warn or "Not found"
    }