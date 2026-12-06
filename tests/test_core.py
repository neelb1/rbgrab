from rbgrab import core, library


class Index:
    def __init__(self, found):
        self.found = found

    def find(self, video_id):
        return self.found


ITEM = {"id": "g2gRpFLEZJg", "title": "Money Twërk", "artist": "Yeat", "duration": "2:41"}


def _cfg(tmp_path):
    return {"download_dir": str(tmp_path / "live"), "playlist": "Live Grabs"}


def test_file_left_in_download_folder_gets_added_to_playlist(tmp_path):
    cfg = _cfg(tmp_path)
    song = tmp_path / "live" / "Yeat - Money Twërk.m4a"
    song.parent.mkdir()
    song.write_bytes(b"x" * 10)

    assert core.grab(cfg, dict(ITEM), library_index=Index(str(song))) == ("done", "Yeat - Money Twërk")
    xml = tmp_path / "live" / "rekordbox.xml"
    assert library.find_video(xml, ITEM["id"]) == "Yeat - Money Twërk"
    # A second grab is now a plain duplicate.
    assert core.grab(cfg, dict(ITEM), library_index=Index(str(song)))[0] == "dupe"


def test_song_in_another_music_folder_is_still_skipped(tmp_path):
    other = tmp_path / "collection" / "Yeat - Money Twërk.m4a"
    other.parent.mkdir()
    other.write_bytes(b"x")
    assert core.grab(_cfg(tmp_path), dict(ITEM), library_index=Index(str(other)))[0] == "dupe"
    assert not (tmp_path / "live" / "rekordbox.xml").exists()


def test_seconds():
    assert core._seconds("2:41") == 161
    assert core._seconds("1:02:03") == 3723
    assert core._seconds("") == 0
    assert core._seconds(None) == 0
