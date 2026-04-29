import flet as ft
import flet_audio as fta

def main(page: ft.Page):

    songs = [
        {"title": "About You", "artist": "The 1975", "album": "Being Funny in a Foreign Language", "file": "audio/about_you.mp3"},
        {"title": "Africa", "artist": "TOTO", "album": "TOTO IV", "file": "audio/africa.mp3"},
        {"title": "Kiss Me", "artist": "Sixpence None The Richer", "album": "Sixpence None The Richer", "file": "audio/kiss_me.mp3"},
        {"title": "L'Appuntamento", "artist": "Ornella Vanoni", "album": "Appuntamento con Ornella Vanoni", "file": "audio/lappuntamento.mp3"},
        {"title": "More Than Words", "artist": "Extreme", "album": "Extreme II: Pornograffitti", "file": "audio/morethanwords.mp3"},
    ]

    index = 0
    playing=False
    audio = fta.Audio(src="audio/about_you.mp3", autoplay=False)
    page.services.append(audio)

    title = ft.Text(size=25, weight="bold")
    artist = ft.Text(size=17, italic=True)
    album = ft.Text(size=15)

    def update():
        song = songs[index]
        title.value = "Title: " + song["title"]
        artist.value = "Artist: " + song["artist"]
        album.value = "Album: " + song["album"]
        page.update()

    async def playpause(e):
        nonlocal playing
        if playing:
            await audio.pause()
            playb.text = "Play"
        else:
            await audio.play()
            playb.text = "Pause"
        playing = not playing
        page.update()

    async def next(e):
        nonlocal index, playing
        index=(index+1)%len(songs)
        audio.src=songs[index]["file"]
        update()
        await audio.play()
        playing=True
        playb.text="Pause"
        page.update()


    async def prev(e):
        nonlocal index, playing
        index=(index-1)%len(songs)
        audio.src=songs[index]["file"]
        update()
        await audio.play()
        playing=True 
        playb.text="Pause"
        page.update

    playb=ft.Button("Play/Pause", on_click=playpause)

    page.add(title, artist, album, ft.Row([ft.Button("Prev", on_click=prev), ft.Button("Play/Pause", on_click=playpause), ft.Button("Next", on_click=next),]))
    update()
    
ft.app(target=main, assets_dir="assets")