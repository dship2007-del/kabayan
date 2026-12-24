# Kabayan — based on Ubuntu

> **Status: pumasa sa buong test install — 24 Dec 2026.**
> Sinubukan ang kit na ito sa isang test machine at pumasa ang
> lahat ng check, kasama ang pag-restart. Susunod: pilot sa
> tunay na laptop.

**Kabayan** is a small set of settings, artwork and a Tagalog guide
that turns a normal Ubuntu install into a friendlier start for
Filipinos — especially kababayan in Australia who are new to Linux.

Kabayan is **not** a modified Ubuntu download. You download Ubuntu
yourself, from Canonical. Kabayan is only the list of instructions
(the `user-data` and `autoinstall.yaml` in this repository), our own
wallpaper, and our own scripts.

> Kabayan is a community project by Dennis Levanza & Trinity.
> We are not connected to, or endorsed by, Canonical or Ubuntu.
> Almost everything in Ubuntu is open source; it also includes some
> proprietary firmware and drivers so your hardware works.

## Paano mag-install (how to install)

Kailangan: isang USB stick (8 GB o mas malaki), internet habang
nag-i-install, at isang PC na puwedeng burahin ang laman.

> **BABALA: Mabubura ang buong laman ng disk ng PC na ito.
> Mag-backup muna ng mga file mo bago magsimula.**

1. I-download ang Ubuntu Desktop mula sa **ubuntu.com**.
2. Gawin itong bootable USB (may gabay sa ubuntu.com).
3. I-boot ang PC mula sa USB at simulan ang installer. Sagutin ang
   mga unang screen (wika, keyboard) at **kumonekta sa internet.**
   Kung may alok na i-update ang installer, puwede mo muna itong
   i-skip.
4. Piliin ang **Install Ubuntu**.
5. Sa **"Type of installation"**, piliin ang
   **"Automated with autoinstall file"**.
6. Ilagay ang link na ito, tapos pindutin ang **Import**:

   `https://askkabayan.com/k/autoinstall.yaml`

   (Maikling link ito na papunta rin sa parehong file. Kung sakaling
   ayaw itong tanggapin ng installer, gamitin ang mahabang anyo ng
   parehong link: `https://raw.githubusercontent.com/dship2007-del/kabayan/main/autoinstall.yaml`)

7. Sagutin ang dalawang screen na natitira: ang pangalan/password mo,
   at ang pag-confirm ng disk. Iyon lang — ang iba ay nasagot na.
8. Sa unang login, kusang mag-aayos ang Kabayan at bubukas ang
   Tagalog na gabay.

### Reserbang paraan (kung walang "Automated" na pagpipilian)

Sa boot menu ("Try or Install Ubuntu"), **huwag munang pindutin ang
Enter** — pindutin ang **e** para ma-edit ang linya. Sa dulo ng
linyang nagsisimula sa `linux`, idagdag ito (may isang space bago
ang `autoinstall`), tapos pindutin ang **Ctrl+X**:

`autoinstall ds=nocloud-net;s=https://raw.githubusercontent.com/dship2007-del/kabayan/main/`

## Ano ang kasama

- Mga sagot na handa na: wika (English AU), keyboard, oras
  (kusang pipiliin base sa lokasyon mo — puwede mong palitan),
  drivers at codecs
- Sariling wallpaper ng Kabayan
- Firefox (kasama na sa Ubuntu) at Thunderbird para sa email
- Tagalog na gabay sa unang bukas — nandoon ang mga link sa myGov,
  Centrelink (Services Australia) at Filipino Aussie Tambayan

## Ano ang HINDI kasama, at bakit

- **SSH at Tailscale ay hindi kasama at hindi ini-install.**
  Kailangan lang ang remote access kung may kilala kang tutulong sa
  iyo nang malayuan. Kung kakailanganin mo iyon balang araw, hiwalay
  itong ise-setup nang may gabay — hindi ito kusang bubuksan.
- Walang password sa kahit anong file dito. Ang password mo ay ikaw
  ang gagawa, sa installer mismo.

## Sino ang gumawa

Gawa ni **Dennis Levanza & Trinity** — isang Filipino mechanical
fitter sa Perth at ang kanyang AI partner — para sa mga kababayang
nagsisimula at nahihirapan, bilang patunay na hindi kailangang IT ang
trabaho mo para makabuo ng isang bagay, kung susundin mo ang puso mo
at ang pangarap mo.

Mga iba pa naming ginawa: Filipino Aussie Tambayan, Pat's Housing
Guide, KaTeller.
