%bcond_with     32bit

Name:           dav1d
Version:        1.5.3
Release:        1%{?dist}
Summary:        Open-source AV1 decoder
Summary(ru):    Декодер AV1 с открытым исходным кодом
License:        BSD-2-Clause AND ISC
URL:            https://code.videolan.org/videolan/dav1d
Source0:        %{url}/-/archive/%{version}/%{name}-%{version}.tar.bz2

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  meson >= 0.49.0
BuildRequires:  nasm >= 2.14
BuildRequires:  pkgconfig(libxxhash)

Requires:       libdav1d%{?_isa} = %{version}-%{release}

%description
dav1d is a fast AV1 decoder library designed for high performance and efficiency. It enables AV1 video decoding and can be integrated into various multimedia applications for high-quality playback.

%description -l ru
dav1d — быстрая библиотека декодера AV1, разработанная для высокой производительности и эффективности. Она обеспечивает декодирование видео в формате AV1 и может использоваться в различных мультимедийных приложениях для воспроизведения видео высокого качества.

%package -n libdav1d
Summary:        Library for decoding AV1 video format
Summary(ru):    Библиотека для декодирования видео в формате AV1

%description -n libdav1d
The libdav1d library provides AV1 video decoding functionality. It is part of the dav1d project and is used to integrate AV1 support into multimedia applications.

%description -l ru -n libdav1d
Библиотека libdav1d предоставляет функциональность для декодирования видео в формате AV1. Она является частью проекта dav1d и используется для интеграции поддержки AV1 в различные мультимедийные приложения.

%package -n libdav1d-devel
Summary:        Development files for the dav1d library
Summary(ru):    Файлы разработчика для библиотеки dav1d
Requires:       libdav1d%{?_isa} = %{version}-%{release}

%description -n libdav1d-devel
Headers and development files for building applications that use dav1d.

%description -l ru -n libdav1d-devel
Заголовочные файлы и прочие материалы для сборки приложений, использующих dav1d.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -p1 -n %{name}-%{version}

%build
%meson
%meson_build

%if %{with 32bit}
%meson32
%meson32_build
%endif

%install
%meson_install

%if %{with 32bit}
%meson32_install
%endif

%check
%meson_test

%post -n libdav1d -p /sbin/ldconfig
%postun -n libdav1d -p /sbin/ldconfig

%files
%doc CONTRIBUTING.md NEWS README.md
%{_bindir}/dav1d

%files -n libdav1d
%license COPYING doc/PATENTS
%{_libdir}/libdav1d.so.7{,.*}

%files -n libdav1d-devel
%{_includedir}/dav1d/
%{_libdir}/libdav1d.so
%{_libdir}/pkgconfig/dav1d.pc

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Tue Jan 27 2026 NiceOS Team <niceos@ncsgp.ru> - 1.5.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
