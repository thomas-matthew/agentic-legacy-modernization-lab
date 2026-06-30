from pathlib import Path

from modernization_lab.analyzer import analyze_project, render_markdown_report


FIXTURES = Path(__file__).parent / "fixtures" / "claims_batch"


def test_analyze_project_extracts_inventory_calls_and_data_access():
    report = analyze_project(FIXTURES)

    assert [component.name for component in report.components] == [
        "CLAIMB01.nsp",
        "CLAIMVAL.nss",
        "CLAIMHDR.nsd",
    ]
    assert report.calls == [{"caller": "CLAIMB01", "callee": "CLAIMVAL"}]
    assert {
        "program": "CLAIMB01",
        "operation": "READ",
        "target": "CLAIMHDR-VIEW",
    } in report.data_access
    assert {
        "program": "CLAIMB01",
        "operation": "UPDATE",
        "target": "CLAIMHDR-VIEW",
    } in report.data_access


def test_analyze_project_identifies_business_rules_and_risks():
    report = analyze_project(FIXTURES)

    assert {
        "program": "CLAIMB01",
        "condition": "IF CLAIM-STATUS = 'P'",
        "action": "MOVE 'R' TO CLAIM-STATUS",
    } in report.business_rules
    assert {
        "program": "CLAIMB01",
        "risk": "Hard-coded business value",
        "detail": "IF CLAIM-STATUS = 'P'",
    } in report.risks


def test_render_markdown_report_contains_portfolio_safe_sections():
    report = analyze_project(FIXTURES)
    markdown = render_markdown_report(report)

    assert "# Legacy Modernization Analysis: claims_batch" in markdown
    assert "## Component Inventory" in markdown
    assert "CLAIMB01 --> CLAIMVAL" in markdown
    assert "## Public-Safety Note" in markdown
    assert "synthetic" in markdown.lower()
