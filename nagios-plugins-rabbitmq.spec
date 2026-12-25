#
# Conditional build:
%bcond_without	tests		# script compile tests
#
%define		plugin	rabbitmq
Summary:	Nagios plugin to rabbitmq
Summary(pl.UTF-8):	Wtyczka Nagiosa sprawdzająca rabbitmq
Name:		nagios-plugins-%{plugin}
Version:	2.0.3
Release:	1
License:	Apache License v2.0
Group:		Networking
Source0:	https://github.com/nagios-plugins-rabbitmq/nagios-plugins-rabbitmq/archive/%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	2cb6d48aeacc4e50ea06819633a9a44b
Source1:	check_rabbitmq_alive.cfg
Source2:	check_rabbitmq_overview.cfg
Source3:	check_rabbitmq_objects.cfg
Source4:	check_rabbitmq_queue.cfg
Source5:	check_rabbitmq_server.cfg
Patch0:		%{name}-getopt.patch
URL:		https://github.com/nagios-plugins-rabbitmq/nagios-plugins-rabbitmq
BuildRequires:	perl-Module-Build
BuildRequires:	perl-devel >= 1:5.8.0
BuildRequires:	rpm-perlprov >= 4.1-13
BuildRequires:	sed >= 4.0
%if %{with tests}
BuildRequires:	perl-JSON >= 2.12
BuildRequires:	perl-Monitoring-Plugin
BuildRequires:	perl-Test-Script
BuildRequires:	perl-URI >= 1.35
BuildRequires:	perl-libwww
%endif
Requires:	nagios-common
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%define		_sysconfdir	/etc/nagios/plugins
%define		plugindir	%{_prefix}/lib/nagios/plugins

%description
Nagios plugin to check rabbitmq.

%description -l pl.UTF-8
Wtyczka Nagiosa sprawdzająca rabbitmq.

%prep
%setup -q
%patch -P0 -p1

%build
%{__perl} Build.PL \
	installdirs=vendor
./Build

# t/1_checks_scripts.t needs a live RabbitMQ server
%{?with_tests:./Build test --test_files t/0_compile_scripts.t}

%install
rm -rf $RPM_BUILD_ROOT
./Build pure_install \
	destdir=$RPM_BUILD_ROOT
%{__rm} $RPM_BUILD_ROOT%{perl_vendorarch}/auto/nagios-plugins-rabbitmq/.packlist

install -d $RPM_BUILD_ROOT{%{_sysconfdir},%{plugindir}}
mv $RPM_BUILD_ROOT{%{_bindir}/*,%{plugindir}}
cp -p %{SOURCE1} %{SOURCE2} %{SOURCE3} %{SOURCE4} %{SOURCE5} $RPM_BUILD_ROOT%{_sysconfdir}

%{__sed} -i -e '1s,^#!.*env perl,#!%{__perl},' $RPM_BUILD_ROOT%{plugindir}/*

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc README.md
%attr(640,root,nagios) %config(noreplace) %verify(not md5 mtime size) %{_sysconfdir}/check_%{plugin}*.cfg
%attr(755,root,root) %{plugindir}/check_rabbitmq_aliveness
%attr(755,root,root) %{plugindir}/check_rabbitmq_cluster
%attr(755,root,root) %{plugindir}/check_rabbitmq_connections
%attr(755,root,root) %{plugindir}/check_rabbitmq_exchange
%attr(755,root,root) %{plugindir}/check_rabbitmq_objects
%attr(755,root,root) %{plugindir}/check_rabbitmq_overview
%attr(755,root,root) %{plugindir}/check_rabbitmq_partition
%attr(755,root,root) %{plugindir}/check_rabbitmq_queue
%attr(755,root,root) %{plugindir}/check_rabbitmq_server
%attr(755,root,root) %{plugindir}/check_rabbitmq_shovels
%attr(755,root,root) %{plugindir}/check_rabbitmq_watermark
%{_mandir}/man1/check_rabbitmq_aliveness.1p*
%{_mandir}/man1/check_rabbitmq_cluster.1p*
%{_mandir}/man1/check_rabbitmq_connections.1p*
%{_mandir}/man1/check_rabbitmq_exchange.1p*
%{_mandir}/man1/check_rabbitmq_objects.1p*
%{_mandir}/man1/check_rabbitmq_overview.1p*
%{_mandir}/man1/check_rabbitmq_partition.1p*
%{_mandir}/man1/check_rabbitmq_queue.1p*
%{_mandir}/man1/check_rabbitmq_server.1p*
%{_mandir}/man1/check_rabbitmq_shovels.1p*
%{_mandir}/man1/check_rabbitmq_watermark.1p*
