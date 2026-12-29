%define debug_package %{nil}
%define __strip /bin/true

Name:           osu-lazer
Version:        %{_osu_version}
Release:        %{_osu_release}%{?dist}
Summary:        A free-to-win rhythm game (osu!lazer, Fedora aarch64)
License:        MIT
URL:            https://github.com/ppy/osu
BuildArch:      aarch64
AutoReqProv:    no

Source0:        %{name}-%{version}.tar.gz

BuildRequires:  desktop-file-utils
Requires:       libicu
Requires:       openssl-libs
Requires:       krb5-libs
Requires:       zlib-ng-compat
Requires:       mesa-libGL
Requires:       mesa-libEGL
Requires:       libX11
Requires:       libXrandr
Requires:       libXext
Requires:       libXi
Requires:       libXcursor
Requires:       libwayland-client
Requires:       libwayland-egl
Requires:       libwayland-cursor
Requires:       libxkbcommon
Requires:       alsa-lib
Requires:       pulseaudio-libs
Requires:       desktop-file-utils
Requires:       hicolor-icon-theme

%description
osu!lazer built cleanly from upstream ppy/osu for Fedora aarch64.

%prep
%setup -q

%build
# Built in build-rpm.sh via dotnet publish.

%install
install -d %{buildroot}%{_libdir}/osu-lazer
cp -a publish/. %{buildroot}%{_libdir}/osu-lazer/
chmod 0755 %{buildroot}%{_libdir}/osu-lazer/osu!

install -d %{buildroot}%{_bindir}
cat > %{buildroot}%{_bindir}/osu-lazer <<WRAPPER
#!/bin/sh
export OSU_EXTERNAL_UPDATE_PROVIDER=1
exec %{_libdir}/osu-lazer/osu! "\$@"
WRAPPER
chmod 0755 %{buildroot}%{_bindir}/osu-lazer

install -Dm0644 lazer.png %{buildroot}%{_datadir}/icons/hicolor/256x256/apps/osu-lazer.png

install -d %{buildroot}%{_datadir}/applications
cat > %{buildroot}%{_datadir}/applications/osu-lazer.desktop <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=osu!lazer
Comment=A free-to-win rhythm game
Exec=/usr/bin/osu-lazer %U
Icon=osu-lazer
Terminal=false
Categories=Game;ActionGame;
MimeType=x-scheme-handler/osu;application/x-osu-beatmap-archive;application/x-osu-skin-archive;application/x-osu-replay;
StartupWMClass=osu!
DESKTOP
desktop-file-validate %{buildroot}%{_datadir}/applications/osu-lazer.desktop

%files
%{_bindir}/osu-lazer
%{_libdir}/osu-lazer
%{_datadir}/icons/hicolor/256x256/apps/osu-lazer.png
%{_datadir}/applications/osu-lazer.desktop

%changelog
* %{_build_date} Lymeeee <mr_xunyu@163.com> - %{_osu_version}-%{_osu_release}
- Automated Fedora 45 aarch64 build from upstream ppy/osu
