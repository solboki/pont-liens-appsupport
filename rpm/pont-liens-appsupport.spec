Name:       pont-liens-appsupport
Summary:    Open links from Android apps with the Sailfish browser chooser
Version:    0.1.0
Release:    1
License:    MIT
BuildArch:  noarch
URL:        https://github.com/solboki/pont-liens-appsupport
Source0:    %{name}-%{version}.tar.gz
Requires:   python3-base
Requires:   python3-dbus
Requires:   python3-gobject

%description
By default AppSupport opens links from Android apps straight in Sailfish
Browser. This package redirects them to the Sailfish "open with" chooser,
so any installed native browser can be picked.

%prep
%setup -q

%install
install -D -m 0755 pont-liens %{buildroot}/usr/libexec/%{name}/pont-liens
install -D -m 0644 fr.solodki.PontLiens.service %{buildroot}/usr/share/dbus-1/services/fr.solodki.PontLiens.service
install -D -m 0644 96-pont-liens.conf %{buildroot}/etc/appsupport.conf.d/96-pont-liens.conf

%files
%license LICENSE
%doc README.md
/usr/libexec/%{name}/pont-liens
/usr/share/dbus-1/services/fr.solodki.PontLiens.service
%config /etc/appsupport.conf.d/96-pont-liens.conf
