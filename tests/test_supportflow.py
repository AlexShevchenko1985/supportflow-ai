from supportflow.preview import build_unresolved_headings


def test_build_unresolved_headings(tmp_path):
    file_path = tmp_path / "ticket.csv"
    content = (
        "id,subject,is_resolved\n"
        "601,  Delivery question  ,false\n"
        "602,Refund request,true\n"
        "603,Login problem,false\n"
    )
    file_path.write_text(content, encoding="utf-8")
    result = build_unresolved_headings(file_path)
    assert result == [
        "Ticket #601: Delivery question",
        "Ticket #603: Login problem",
    ]


def test_build_unresolved_headings_empty_list(tmp_path):
    file_path = tmp_path / "ticket.csv"
    content = (
        "id,subject,is_resolved\n"
        "601,  Delivery question  ,true\n"
        "602,Refund request,true\n"
        "603,Login problem,true\n"
    )
    file_path.write_text(content, encoding="utf-8")
    result = build_unresolved_headings(file_path)
    assert result == []


def test_build_unresolved_headings_no_rows(tmp_path):
    file_path = tmp_path / "ticket.csv"
    content = "id,subject,is_resolved\n"
    file_path.write_text(content, encoding="utf-8")
    result = build_unresolved_headings(file_path)
    assert result == []
