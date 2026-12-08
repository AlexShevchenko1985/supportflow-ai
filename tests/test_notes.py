import pytest

from supportflow.notes import TicketNote


def test_ticket_notes_have_independent_tags():
    first_note = TicketNote("text1")
    second_note = TicketNote("text2")
    first_note.tags.append("delivery")

    assert first_note.tags == ["delivery"]
    assert second_note.tags == []
    assert first_note.tags is not second_note.tags


def test_ticket_note_cleans_text():
    note = TicketNote(" Address confirmed  ")
    assert note.text == "Address confirmed"


def test_ticket_note_rejects_blank_text():

    with pytest.raises(ValueError, match="Note text cannot be empty"):
        TicketNote(" ")
