#!/bin/bash
set -euxo pipefail

: "${OSU_TAG:?OSU_TAG is required}"
: "${OSU_VERSION:?OSU_VERSION is required}"
: "${OSU_REL:=1}"

dnf -y -q install \
    dotnet-sdk-10.0 \
    rpm-build \
    desktop-file-utils \
    tar \
    gzip \
    findutils >/dev/null

export DOTNET_CLI_TELEMETRY_OPTOUT=1
export DOTNET_NOLOGO=1

rm -rf /tmp/osu-publish /tmp/osu-stage ~/rpmbuild /work/out-rpm
mkdir -p /tmp/osu-publish /tmp/osu-stage/"osu-lazer-${OSU_VERSION}" ~/rpmbuild/SOURCES ~/rpmbuild/RPMS /work/out-rpm

dotnet publish /work/upstream-src/osu.Desktop/osu.Desktop.csproj \
    -c Release \
    -r linux-arm64 \
    --self-contained true \
    -p:Version="${OSU_VERSION}" \
    -p:InformationalVersion="${OSU_TAG}" \
    -p:DebugType=none \
    -p:DebugSymbols=false \
    -o /tmp/osu-publish

cp -a /tmp/osu-publish/. /tmp/osu-stage/"osu-lazer-${OSU_VERSION}"/publish/
cp /work/upstream-src/assets/lazer.png /tmp/osu-stage/"osu-lazer-${OSU_VERSION}"/lazer.png

tar -C /tmp/osu-stage -czf ~/rpmbuild/SOURCES/"osu-lazer-${OSU_VERSION}.tar.gz" "osu-lazer-${OSU_VERSION}"

BUILD_DATE="$(LC_ALL=C date '+%a %b %d %Y')"
rpmbuild -bb \
    --define "_osu_version ${OSU_VERSION}" \
    --define "_osu_release ${OSU_REL}" \
    --define "_build_date ${BUILD_DATE}" \
    /work/packaging/osu-lazer.spec

cp ~/rpmbuild/RPMS/aarch64/*.rpm /work/out-rpm/
(cd /work/out-rpm && sha256sum *.rpm > SHA256SUMS.txt)
