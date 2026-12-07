# notes/tests.py
from django.test import TestCase
from django.urls import reverse

from .forms import NoteForm
from .models import Note


class NoteModelTest(TestCase):
    """Tests for the Note model."""

    def setUp(self):
        """Create one note before each test."""
        self.note = Note.objects.create(
            title="Test Note",
            content="This is a test note.",
        )

    def test_note_has_title(self):
        """A saved note keeps the title it was given."""
        note = Note.objects.get(pk=self.note.pk)
        self.assertEqual(note.title, "Test Note")

    def test_note_has_content(self):
        """A saved note keeps the content it was given."""
        note = Note.objects.get(pk=self.note.pk)
        self.assertEqual(note.content, "This is a test note.")

    def test_created_at_is_set_automatically(self):
        """created_at is filled in without us providing it."""
        self.assertIsNotNone(self.note.created_at)

    def test_str_returns_title(self):
        """str(note) shows the title."""
        self.assertEqual(str(self.note), "Test Note")

    def test_title_max_length(self):
        """The title field allows at most 100 characters."""
        max_length = Note._meta.get_field("title").max_length
        self.assertEqual(max_length, 100)


class NoteFormTest(TestCase):
    """Tests for the NoteForm."""

    def test_form_is_valid_with_good_data(self):
        """A title and content make a valid form."""
        form = NoteForm(data={"title": "Shopping", "content": "Milk"})
        self.assertTrue(form.is_valid())

    def test_form_is_invalid_without_title(self):
        """A missing title is rejected, with an error on 'title'."""
        form = NoteForm(data={"title": "", "content": "Milk"})
        self.assertFalse(form.is_valid())
        self.assertIn("title", form.errors)

    def test_form_is_invalid_without_content(self):
        """Missing content is rejected, with an error on 'content'."""
        form = NoteForm(data={"title": "Shopping", "content": ""})
        self.assertFalse(form.is_valid())
        self.assertIn("content", form.errors)

    def test_form_rejects_too_long_title(self):
        """A title over 100 characters is rejected."""
        form = NoteForm(data={"title": "x" * 101, "content": "Milk"})
        self.assertFalse(form.is_valid())


class NoteUrlTest(TestCase):
    """Tests that the URL names point to the expected addresses."""

    def test_url_paths(self):
        """reverse() builds the expected paths."""
        self.assertEqual(reverse("note_list"), "/")
        self.assertEqual(reverse("note_create"), "/note/new/")
        self.assertEqual(reverse("note_detail", args=[1]), "/note/1/")
        self.assertEqual(reverse("note_update", args=[1]), "/note/1/update/")
        self.assertEqual(reverse("note_delete", args=[1]), "/note/1/delete/")


class NoteViewTest(TestCase):
    """Tests for the five views (create, read, update, delete)."""

    def setUp(self):
        """Create one note before each test."""
        self.note = Note.objects.create(
            title="Test Note",
            content="This is a test note.",
        )

    # ----- Read -----
    def test_list_view_shows_notes(self):
        """The list page loads and shows the note's title."""
        response = self.client.get(reverse("note_list"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "notes/note_list.html")
        self.assertContains(response, "Test Note")

    def test_list_view_when_empty(self):
        """With no notes, the list page shows a friendly message."""
        Note.objects.all().delete()
        response = self.client.get(reverse("note_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "No notes yet")

    def test_detail_view_shows_note(self):
        """The detail page shows the title and content."""
        url = reverse("note_detail", args=[self.note.pk])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Note")
        self.assertContains(response, "This is a test note.")

    def test_detail_view_missing_note_gives_404(self):
        """Asking for a note that does not exist gives a 404."""
        response = self.client.get(reverse("note_detail", args=[9999]))
        self.assertEqual(response.status_code, 404)

    # ----- Create -----
    def test_create_view_shows_blank_form(self):
        """GET on the create page shows an empty form."""
        response = self.client.get(reverse("note_create"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "notes/note_form.html")

    def test_create_view_saves_valid_note(self):
        """POST with valid data saves a note and redirects to the list."""
        response = self.client.post(
            reverse("note_create"),
            {"title": "New Note", "content": "New content"},
        )
        self.assertRedirects(response, reverse("note_list"))
        self.assertEqual(Note.objects.count(), 2)
        self.assertTrue(Note.objects.filter(title="New Note").exists())

    def test_create_view_rejects_invalid_note(self):
        """POST with an empty title saves nothing and shows the form."""
        response = self.client.post(
            reverse("note_create"),
            {"title": "", "content": "No title"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Note.objects.count(), 1)
        self.assertIn("title", response.context["form"].errors)

    # ----- Update -----
    def test_update_view_prefills_form(self):
        """GET on the edit page shows the existing note's text."""
        url = reverse("note_update", args=[self.note.pk])
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Note")

    def test_update_view_saves_changes(self):
        """POST with new text changes the note."""
        url = reverse("note_update", args=[self.note.pk])
        response = self.client.post(
            url,
            {"title": "Changed Title", "content": "Changed content"},
        )
        self.assertRedirects(response, reverse("note_list"))
        self.note.refresh_from_db()
        self.assertEqual(self.note.title, "Changed Title")
        self.assertEqual(self.note.content, "Changed content")

    def test_update_view_missing_note_gives_404(self):
        """Editing a note that does not exist gives a 404."""
        response = self.client.get(reverse("note_update", args=[9999]))
        self.assertEqual(response.status_code, 404)

    # ----- Delete -----
    def test_delete_view_removes_note(self):
        """Deleting removes the note and redirects to the list."""
        url = reverse("note_delete", args=[self.note.pk])
        response = self.client.get(url)
        self.assertRedirects(response, reverse("note_list"))
        self.assertFalse(Note.objects.filter(pk=self.note.pk).exists())

    def test_delete_view_missing_note_gives_404(self):
        """Deleting a note that does not exist gives a 404."""
        response = self.client.get(reverse("note_delete", args=[9999]))
        self.assertEqual(response.status_code, 404)