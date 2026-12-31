<p align="center"><img src="pictures/zm2.jpg" alt="ZM2" width="100%"></p>

<h1 align="center">ZM2 Mods</h1>

<p align="center"><b>Mods and maps for ZM2, made by its players.</b><br>Download them in the game, switch them on and off, share your own.</p>

<p align="center">
<a href="../../issues/new?template=mod.yml"><b>Share a mod</b></a> &nbsp;•&nbsp;
<a href="#get-mods">Get mods</a> &nbsp;•&nbsp;
<a href="#rules">Rules</a> &nbsp;•&nbsp;
<a href="../../issues/new?template=wrong.yml">Something is wrong</a> &nbsp;•&nbsp;
<a href="https://github.com/ItsMeEther/ZM2-Radiant">Make your own map</a>
</p>

<p align="center"><img src="pictures/green.jpg" alt="Nacht der Untoten painted green by a mod" width="100%"><br><sub>Nacht der Untoten with a small test mod that changes its colours</sub></p>

## Get mods

<img src="pictures/menu.jpg" alt="The menu of the game with Mods chosen" width="38%" align="right">

In the game: **Mods > Browse mods**. Choose one and download it.

- **On and off:** each mod has its own switch, and one switch turns all of them off.
- **Nothing breaks:** switched off, the game is as it was before.
- **Checked:** the game only takes a file that is exactly the one that was looked at. No programs.

Matches with mods do not count for your career and are played without friends.

The list is new and still empty. **Yours can be the first.**

<br clear="right">

## Share a mod

<table>
<tr><td align="center" width="40"><b>1</b></td><td>In the game open <b>Mods > My mods</b>, choose your mod and press <b>E</b>. The game makes one file out of it, <code>yourmod.zmmap</code>, in its folder <code>map-files</code>.</td></tr>
<tr><td align="center" width="40"><b>2</b></td><td>Put that file on GitHub: make a repository of your own, choose <b>Releases > Create a new release</b>, drop the file there and publish it.</td></tr>
<tr><td align="center" width="40"><b>3</b></td><td>Copy the address of the file in the release and <a href="../../issues/new?template=mod.yml"><b>fill in the form</b></a>.</td></tr>
</table>

Every mod is looked at before it is on the list. A new version: put it into a new release and fill in the form again.

No map yet? [ZM2 Radiant](https://github.com/ItsMeEther/ZM2-Radiant) is the editor to make one. Prefabs, models and other things for it have their place there too.

## Rules

- **Only what you made yourself or may share.** No files of Call of Duty or any other game, and no maps converted from other games or from the Steam Workshop.
- **No programs.** The game takes only `.txt`, `.ff`, `.kbz`, `.iwd`, `.map`, `.png` and `.jpg`.
- **Say who helped you**, and what others may do with your mod.

## Something is wrong with a mod?

[Tell us](../../issues/new?template=wrong.yml) and say which mod it is. If it is your work and somebody else shared it, say so and it is taken off the list.

<details>
<summary>For whoever looks after this page</summary>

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

</details>

---

<p align="center"><sub>ZM2 is made by fans. It does not belong to Activision or Treyarch and is not supported by them.<br>Call of Duty is a trademark of Activision.</sub></p>
