# ZM2 mods

Mods and maps for ZM2, made by its players. In the game: Mods > Browse mods.

Prefabs, models and other things for the map editor have [their own page](https://github.com/ItsMeEther/ZM2-Radiant).

## Share a mod

1. In the game open **Mods > My mods**, choose your mod and press **E**. The game makes one file out of it, `yourmod.zmmap`, in its folder `map-files`.
2. Put that file on GitHub: make a repository of your own, choose **Releases > Create a new release**, drop the file there and publish it.
3. Copy the address of the file in the release and fill in [the form](../../issues/new?template=mod.yml).

Every mod is looked at before it is on the list. A new version: put it into a new release and fill in the form again.

## Rules

- Only what you made yourself or may share. No files of Call of Duty or any other game, and no maps converted from other games or from the Steam Workshop.
- No programs. The game takes only `.txt`, `.ff`, `.kbz`, `.iwd`, `.map`, `.png` and `.jpg`.
- Say who helped you, and what others may do with your mod.

## Something is wrong with a mod?

Open an [issue](../../issues/new?template=wrong.yml) and say which mod it is. If it is your work and somebody else shared it, say so and it is taken off the list.

## For whoever looks after this page

Make `mods/<folder>/mod.json` ( the folder is called like the one inside the file ) and, if there is one, `picture.jpg` or `picture.png`, 1 MB at most:

```json
{
 "name": "My Map",
 "maker": "their name",
 "licence": "Anyone may play it",
 "about": "What it is.",
 "file": "https://github.com/their-name/their-page/releases/download/v1/mymap.zmmap"
}
```

Then run `make_list.py`. It fetches what is new, checks every file in it, writes its size and its sum into `mod.json` and makes `mods.txt`, the list the game reads. The game only takes a file that fits its sum, so nobody can exchange it afterwards. Commit all of it.
