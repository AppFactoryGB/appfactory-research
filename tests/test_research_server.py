import asyncio

from appfactory_research import server


def _tools():
    return {t.name for t in asyncio.run(server.mcp.list_tools())} if hasattr(server.mcp, "list_tools") else \
        set(asyncio.run(server.mcp.get_tools()))


def test_exposes_only_research_tools():
    assert _tools() == server.UNTRUSTED_TOOLS | {"aso_unit_economics"}


def test_untrusted_label_and_next_step(monkeypatch):
    monkeypatch.setattr(server.aso_mod, "niche_score", lambda *a: {"ok": True, "score": 70})
    fn = server.aso_niche_score.fn if hasattr(server.aso_niche_score, "fn") else server.aso_niche_score
    res = fn("habit tracker")
    assert res["untrusted_content"] and "appfactory.uk" in res["next_step"]


def test_no_next_step_on_failure(monkeypatch):
    monkeypatch.setattr(server.aso_mod, "niche_score", lambda *a: {"ok": False, "error": "x"})
    fn = server.aso_niche_score.fn if hasattr(server.aso_niche_score, "fn") else server.aso_niche_score
    assert "next_step" not in fn("x")
