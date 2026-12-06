Name:           hellocopr
Version:        1.0.1
Release:        1%{?dist}
Summary:        A trivial program to show packaging with tito and Copr

License:        MIT
URL:            https://github.com/babisdanias/hellocopr
# Sources can be obtained by
# git clone https://github.com/<github_username>/hellocopr
# cd hellocopr
# tito build --tgz
Source0:        %{name}-%{version}.tar.gz

BuildArch:      noarch
BuildRequires:  python3-devel

%description
Hellocopr is a demo program that prints a greeting and its version.
It shows how to package software with tito and build it in Copr.

%prep
%autosetup

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -L hellocopr

%files -f %{pyproject_files}
%{_bindir}/hellocopr

%changelog
* Sun Dec 06 2026 Babis 1.0.1-1
- Single-source the program version
  (289634866+babisdanias@users.noreply.github.com)

* Sun Dec 06 2026 Babis 1.0.0-1
- new package built with tito

