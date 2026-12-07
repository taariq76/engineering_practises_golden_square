from lib.music_library import *

def test_no_tracks_added_returns_empty_list():
    myplaylist = Playlist()
    assert myplaylist.all() == []

def test_one_track_added_returns_list_containing_that_track():
    myplaylist = Playlist()
    myplaylist.add("Jingle Bells")
    myplaylist.add("White Christmas")
    myplaylist.add("All I Want for Christmas")
    assert myplaylist.all() == ["Jingle Bells", "White Christmas", "All I Want for Christmas"]

def test_few_tracks_added_returns_list_in_order_added():
    myplaylist = Playlist()
    myplaylist.add("Jingle Bells")
    myplaylist.add("White Christmas")
    myplaylist.add("All I Want for Christmas")
    assert myplaylist.all() == ["Jingle Bells", "White Christmas", "All I Want for Christmas"]

def test_same_track_added_listed_twice():
    myplaylist = Playlist()
    myplaylist.add("Jingle Bells")
    myplaylist.add("Jingle Bells")
    assert myplaylist.all() == ["Jingle Bells", "Jingle Bells"]