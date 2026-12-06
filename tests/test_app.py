from app import add, pending_after_shift, subtract
from ticket_collections import get_unresolved_ids, with_extra_category
from ticket_fields import has_ticket_subject, normalize_category, parse_ticket_count
from ticket_flow import (
    count_available_tickets,
    get_workload_label,
    process_tickets_with_budget,
)
from ticket_functions import add_ticket_tag, collect_ticket, prepare_ticket_reply


def test_add_positive_numbers():
    assert add(5, 7) == 12


def test_add_zero():
    assert add(8, 0) == 8


def test_add_negative_numbers():
    assert add(-3, -4) == -7


def test_subtract_positive_result():
    assert subtract(10, 3) == 7


def test_subtract_negative_result():
    assert subtract(3, 10) == -7


def test_subtract_equal_numbers():
    assert subtract(5, 5) == 0


def test_pending_after_shift_positive_numbers():
    assert pending_after_shift(9, 4, 5) == 8


def test_pending_after_shift_all_resolved():
    assert pending_after_shift(5, 5, 10) == 0


def test_pending_after_shift_without_new_tickets():
    assert pending_after_shift(10, 0, 5) == 5


def test_normalize_category_strip():
    assert normalize_category(" test   ") == "test"


def test_normalize_category_lower():
    assert normalize_category("TEST") == "test"


def test_normalize_category_strip_lower():
    assert normalize_category("  DeLiVeRy ") == "delivery"


def test_normalize_category_only_spaces():
    assert normalize_category("   ") == ""


def test_normalize_category_empty_string():
    assert normalize_category("") == ""


def test_parse_ticket_count_check_num():
    assert parse_ticket_count("12") == 12


def test_parse_ticket_count_check_spaces_num():
    assert parse_ticket_count("  7  ") == 7


def test_parse_ticket_count_check_zero():
    assert parse_ticket_count("0") == 0


def test_has_ticket_subject_spases():
    assert has_ticket_subject("  Sdsad ") is True


def test_has_ticket_subject_only_spases():
    assert has_ticket_subject("   ") is False


def test_has_ticket_subject_only_spases_free():
    assert has_ticket_subject("") is False


def test_get_workload_label_no_pending_tickets():
    assert get_workload_label(0) == "No pending tickets"


def test_get_workload_label_normal_workload():
    assert get_workload_label(5) == "Normal workload"


def test_get_workload_label_high_workload():
    assert get_workload_label(6) == "High workload"


def test_process_tickets_with_budget_limit():
    assert process_tickets_with_budget(5, 12, 2) == 2


def test_process_tickets_with_budget_limit_time():
    assert process_tickets_with_budget(5, 7, 4) == 2


def test_process_tickets_with_budget_stop_requests():
    assert process_tickets_with_budget(1, 70, 4) == 1


def test_process_tickets_with_budget_null_limit():
    assert process_tickets_with_budget(1, 70, 0) == 0


def test_process_tickets_with_budget_null_requests():
    assert process_tickets_with_budget(0, 70, 11) == 0


def test_process_tickets_with_budget_null_requests_new():
    assert process_tickets_with_budget(1, 3, 11) == 1


def test_count_available_tickets_skips_selected_number():
    assert count_available_tickets(5, 3) == 4


def test_get_unresolved_ids_all():
    tickets = [
        {"id": 101, "is_resolved": False},
        {"id": 102, "is_resolved": True},
        {"id": 103, "is_resolved": False},
    ]

    assert get_unresolved_ids(tickets) == [101, 103]


def test_get_unresolved_ids_all_complited():
    tickets = [
        {"id": 101, "is_resolved": True},
        {"id": 102, "is_resolved": True},
        {"id": 103, "is_resolved": True},
    ]

    assert get_unresolved_ids(tickets) == []


def test_get_unresolved_ids_empty():
    tickets = []

    assert get_unresolved_ids(tickets) == []


def test_with_extra_category_new_cat_end():
    original = ["cat1", "cat2"]
    result = with_extra_category(original, "cat3")
    assert result.pop() == "cat3"


def test_with_extra_category_original_not_change():
    original = ["cat1", "cat2"]
    with_extra_category(original, "cat3")
    assert original == ["cat1", "cat2"]


def test_with_extra_category_empty():
    original = []
    assert with_extra_category(original, "cat3") == ["cat3"]


def test_updated_deepcopy_with_extra_param():
    original = {"id": 101, "tags": ["delivery"]}
    updated = add_ticket_tag(original, "urgent")
    assert updated["tags"] == ["delivery", "urgent"]


def test_original_deepcopy_with_extra_param():
    original = {"id": 101, "tags": ["delivery"]}
    add_ticket_tag(original, "urgent")
    assert original == {"id": 101, "tags": ["delivery"]}


def test_collect_ticket_calls_are_independent():
    first = collect_ticket(201)
    second = collect_ticket(202)
    assert first == [201]
    assert second == [202]


def test_prepare_ticket_reply_default_values():
    original = {
        "id": 901,
        "subject": "  Refund request  ",
        "tags": ["billing"],
    }

    updated, tag_count = prepare_ticket_reply(
        original,
    )

    assert updated["reply"] == "Refund request — agent: Support"
    assert updated["subject"] == "Refund request"
    assert updated["tags"] == ["billing"]
    assert tag_count == 1


def test_prepare_ticket_reply_explicit_agent_and_tag():
    original = {
        "id": 901,
        "subject": "  Refund request  ",
        "tags": ["billing"],
    }

    updated, tag_count = prepare_ticket_reply(
        original,
        agent="Alex",
        tag="checked",
    )

    assert updated["reply"] == "Refund request — agent: Alex"
    assert updated["subject"] == "Refund request"
    assert updated["tags"] == ["billing", "checked"]
    assert tag_count == 2


def test_prepare_ticket_reply_explicit_agent_and_tag_new():
    original = {
        "id": 901,
        "subject": "  Refund request  ",
        "tags": ["billing"],
    }

    prepare_ticket_reply(original, agent="Alex", tag="checked")
    assert original == {
        "id": 901,
        "subject": "  Refund request  ",
        "tags": ["billing"],
    }
