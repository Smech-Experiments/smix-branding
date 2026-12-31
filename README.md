# Smix branding

The logo, mascot icon, terminal art, `os-release` and fastfetch setup of [Smix](https://github.com/Smech-Experiments/smix),
packaged as `smix-branding`.

```
dpkg-buildpackage -us -uc -b
sudo dpkg -i ../smix-branding_*_all.deb    # needs smix and fastfetch installed
```

`smix-branding` moves Ubuntu's `/usr/lib/os-release` aside with `dpkg-divert`, and puts it back when removed.

## License

CC-BY-SA-4.0, see [LICENSE](LICENSE). Copyright 2026 Smech.

Smix is not affiliated with or endorsed by Roblox, Canonical or the NixOS project.
