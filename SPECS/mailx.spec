Name:           mailx
Version:        12.5
Release:        1%{?dist}
Summary:        Utility for sending and reading email from the command line
Summary(ru):    Утилита для отправки и чтения электронной почты из командной строки
License:        BSD-4-Clause AND MPL-1.1
URL:            https://www.linuxfromscratch.org/blfs/view/12.2-systemd/basicnet/mailx.html
Source0:        https://anduin.linuxfromscratch.org/BLFS/mailx/heirloom-mailx_12.5.orig.tar.gz
Patch0:         https://www.linuxfromscratch.org/patches/blfs/12.2/heirloom-mailx-12.5-fixes-1.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  openssl-devel
Requires:       /usr/sbin/sendmail

Provides:       nail = %{version}-%{release}

%description
mailx is a text-based mail user agent compatible with POSIX mailx. It can send
and read email from the command line and is suitable for interactive use as well
as scripting and batch processing. Heirloom mailx provides support for MIME and
common mail protocols, and can integrate with a local MTA via the sendmail
interface.

%description -l ru
mailx — текстовый почтовый клиент, совместимый с POSIX mailx. Позволяет отправлять
и читать электронную почту из командной строки; подходит как для интерактивной
работы, так и для использования в скриптах и пакетной обработки. Heirloom mailx
поддерживает MIME и распространённые почтовые протоколы и может работать с
локальным MTA через интерфейс sendmail.

%prep
%autosetup -n heirloom-mailx-%{version}

sed -i 's@<openssl@<openssl-1.0/openssl@' openssl.c fio.c makeconfig

%build
make -j1 LDFLAGS+="-L /usr/lib/openssl/" SENDMAIL=/usr/sbin/sendmail

%install
make PREFIX=%{_prefix} UCBINSTALL=%{_bindir}/install install DESTDIR=%{buildroot}
ln -sf mailx %{buildroot}%{_bindir}/mail
ln -sf mailx %{buildroot}%{_bindir}/nail

install -m755 -d %{buildroot}%{_docdir}/heirloom-mailx-%{version}
install -m644 README %{buildroot}%{_docdir}/heirloom-mailx-%{version}

%files
%{_bindir}/mailx
%{_bindir}/mail
%{_bindir}/nail
%doc %{_docdir}/heirloom-mailx-%{version}
%config(noreplace) %{_sysconfdir}/nail.rc
%{_mandir}/man1/mailx.1.gz

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 12.5-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
