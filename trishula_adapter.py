from pinchtab_ref import SovereignPinchTabRef

def parse_dom(html: str):
    return SovereignPinchTabRef.parse_interactive_snapshot(html)
