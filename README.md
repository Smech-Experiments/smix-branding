# Smix branding

The logo, terminal art, `os-release` and fastfetch setup of [Smix](https://github.com/Smech-Experiments/smix),
packaged as `smixdentity`.

```
dpkg-buildpackage -us -uc -b
sudo dpkg -i ../smixdentity_*_all.deb    # needs smix and fastfetch installed
```

`smixdentity` moves Ubuntu's `/usr/lib/os-release` aside with `dpkg-divert`, and puts it back when removed.

## License

CC-BY-SA-4.0, see [LICENSE](LICENSE). Copyright 2026 Smech.

Smix is not affiliated with or endorsed by Roblox, Canonical or the NixOS project.
