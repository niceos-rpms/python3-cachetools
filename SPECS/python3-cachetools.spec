%global srcname cachetools

Name:           python3-cachetools
Version:        5.5.0
Release:        1%{?dist}
Summary:        Cache utilities for Python 3
Summary(ru):    Модули кэширования для Python 3
License:        MIT
URL:            https://pypi.python.org/pypi/%{srcname}
Source0:        https://files.pythonhosted.org/packages/c3/38/a0f315319737ecf45b4319a8cd1f3a908e29d9277b46942263292115eee7/cachetools-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-pip
BuildRequires:  python3-setuptools
BuildRequires:  python3-wheel

Requires:       python3

%description
cachetools provides memoizing collections and decorators, including LRU, LFU,
TTL and other cache implementations. It helps improve application performance
by reducing repeated access to expensive operations.

%description -l ru
cachetools предоставляет коллекции и декораторы для кэширования, включая LRU,
LFU, TTL и другие реализации. Это помогает повысить производительность
приложений за счёт уменьшения числа повторных обращений к ресурсоёмким
операциям.

%prep
%autosetup -p1 -n %{srcname}-%{version}

%build
%pyproject_wheel

%install
%pyproject_install

%check
%{python3} setup.py test

%files
%license LICENSE
%doc CHANGELOG.rst PKG-INFO README.rst
%{python3_sitelib}/%{srcname}/
%{python3_sitelib}/%{srcname}-%{version}.dist-info/

%changelog
* Tue Jan 13 2026 NiceOS Team <niceos@ncsgp.ru> - 5.5.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
