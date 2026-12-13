%define _disable_ld_no_undefined 1
%define _disable_lto 1
%global __requires_exclude ^lib(S57ENC|GARMINHOST|TEXCMP|NMEA0183)\\.so.*$

%define		oname	OpenCPN

Name:		opencpn
Summary:	A concise ChartPlotter/Navigator
Version:	5.10.2
Release:	4
License:	GPLv2+
Group:		Sciences/Geosciences
URL:		https://opencpn.org
Source0:	https://github.com/%{oname}/%{oname}/archive/v%{version}/%{oname}-Release_%{version}.tar.gz
Source1:	opencpn.rpmlintrc
# Clang 23 no longer sees uint32_t through other headers.
# OpenSSL 4 returns a const subject name.
Patch0:		opencpn-5.10.2-stdint.patch
# wx 3.4 list nodes are iterators. Deleting a node no longer unlinks it.
Patch1:		opencpn-5.10.2-wx34-list.patch
# osd_name is a std::string. Unicode _T() is a wide literal.
Patch2:		opencpn-5.10.2-osd-name.patch
# Disclosure arrows are wide literals. wx 3.4 AUI parts are values.
Patch3:		opencpn-5.10.2-wx34-aui.patch
# wx 3.4 list iterators compare with nullptr. NULL is a long.
Patch4:		opencpn-5.10.2-wx34-iterator.patch

BuildRequires:	git
BuildRequires:	cmake
BuildRequires:	make
BuildRequires:	bzip2-devel
BuildRequires:	gpsd-devel
BuildRequires:	pkgconfig(gtest)
BuildRequires:	pkgconfig(gdk-3.0)
BuildRequires:	pkgconfig(gtk+-3.0)
BuildRequires:	mesa-common-devel
#BuildRequires:	wxgtku-devel
BuildRequires:	zlib-devel
BuildRequires:	gettext
BuildRequires:	pkgconfig(cairo)
BuildRequires:	pkgconfig(gl)
BuildRequires:	pkgconfig(glu)
BuildRequires:	pkgconfig(libarchive)
BuildRequires:	pkgconfig(libcurl)
BuildRequires:	pkgconfig(jasper)
BuildRequires:	pkgconfig(libudev)
BuildRequires:	pkgconfig(openssl)
BuildRequires:	pkgconfig(shapelib)
BuildRequires:	pkgconfig(libexif)
BuildRequires:	pkgconfig(libgps)
BuildRequires:	pkgconfig(libelf)
BuildRequires:	pkgconfig(libusb-1.0)
BuildRequires:	pkgconfig(glew)
BuildRequires:	pkgconfig(pangocairo)
BuildRequires:	pkgconfig(portaudio-2.0)
BuildRequires:	pkgconfig(RapidJSON)
BuildRequires:	pkgconfig(sndfile)
BuildRequires:	pkgconfig(sqlite3)
BuildRequires:	pkgconfig(zlib)
BuildRequires:	wxgtku3.4-devel
# Building with TinyXML from repositories causes segfault at start
BuildRequires:	tinyxml-devel

Requires:	gpsd-clients


%description
A cross-platform ship-borne GUI application supporting

* GPS/GPDS Postition Input
* BSB Raster Chart Display
* S57 Vector ENChart Display
* AIS Input Decoding
* Waypoint Autopilot Navigation

Pilot charts can be downloaded from http://opencpn.org/ocpn/downloadpilotcharts

%prep
%setup -q -n %{oname}-Release_%{version}
%autopatch -p1

rm -rf plugins/chartdldr_pi

# Be sure to use system tinyxml headers and not bundled ones
rm -f src/tinyxml*.cpp include/tinyxml.h

%build
%cmake	-DBUNDLE_DOCS=ON \
	-DBUNDLE_TCDATA=ON \
	-DBUNDLE_GSHHS=CRUDE \
 	-DOCPN_BUILD_TEST=OFF \
	-DBUILD_SHARED_LIBS=OFF \
	-DSHAPELIB_INCLUDE_DIR=%{_includedir}/libshp \
	-DSHAPELIB_LIBRARY=%{_libdir}/libshp.so
%make_build

%install
%make_install -C build

%find_lang %{name}
%find_lang %{name}-grib_pi
%find_lang %{name}-dashboard_pi
%find_lang %{name}-wmm_pi

desktop-file-install  \
 --dir=%{buildroot}%{_datadir}/applications \
 --remove-category='Science' \
  %{buildroot}%{_datadir}/applications/%{name}.desktop

cp -f data/license.txt %{buildroot}%{_datadir}/%{name}/doc
#cp -f data/doc/help_en_US.html %{buildroot}%{_datadir}/%{name}/doc

# Remove Debian-only docs
rm -rf %{buildroot}%{_datadir}/doc/%{name}

%files -f %{name}.lang -f %{name}-dashboard_pi.lang -f %{name}-grib_pi.lang -f %{name}-wmm_pi.lang
%doc README
%{_bindir}/*
%dir %{_libdir}/%{name}
%{_libdir}/%{name}/*
%dir %{_datadir}/%{name}
%{_datadir}/%{name}/*
%{_datadir}/applications/%{name}.desktop
%{_datadir}/metainfo/opencpn.appdata.xml
%{_iconsdir}/hicolor/*/apps/%{name}.*
%{_mandir}/man1/opencpn.1.*
%{_mandir}/man1/opencpn-cmd.1.*


%changelog
* Wed Jul 18 2012 Alexander Khrukin <akhrukin@mandriva.org> 3.0.2-1
+ Revision: 810119
- version update 3.0.2

* Sun Jan 15 2012 Andrey Bondrov <abondrov@mandriva.org> 2.5.0-1
+ Revision: 760900
- New version 2.5.0, switch to utf8 version of wxGTK2.8

* Tue Dec 07 2010 Oden Eriksson <oeriksson@mandriva.com> 1.3.6-2mdv2011.0
+ Revision: 613533
- rebuild

* Sun Feb 07 2010 Funda Wang <fwang@mandriva.org> 1.3.6-1mdv2010.1
+ Revision: 501636
- fix summary
- import opencpn

