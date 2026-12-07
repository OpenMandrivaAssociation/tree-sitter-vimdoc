%define     _disable_lto    1
%define     debug_package   %{nil}

%define     tslanguage  vimdoc
%define     libname %mklibname tree-sitter-vimdoc 
%define     devname %mklibname tree-sitter-vimdoc 

Name:       tree-sitter-vimdoc
Version:    4.3.0 
Release:    1
SOURCE0:    https://github.com/neovim/tree-sitter-vimdoc/archive/v%{version}.tar.gz
Summary:    Tree-sitter VIMDOC parser library   
URL:        https://github.com/neovim/tree-sitter-vimdoc
License:    Apache_2.0 
Group:      System/Libraries/C_C++

BuildRequires: make
BuildRequires: tree-sitter_cli

%description
Tree-sitter parser for Vim help files.

# ───────────────────────────────────────────────────────────────────────────── #

%package -n %{libname}
Summary:    Tree-sitter VIMDOC parser library
Group:      System/Libraries/C_C++
Requires:   %{name} = %{EVRD}

%description -n %{libname}
Tree-sitter VIMDOC parser library.

# ───────────────────────────────────────────────────────────────────────────── #

%package -n %{libname}-static
Summary:    Tree-sitter VIMDOC parser static library 
Group:      System/Libraries/C_C++

%description -n %{libname}-static
Tree-sitter VIMDOC parser static library

# ───────────────────────────────────────────────────────────────────────────── #

%package -n %{libname}-devel
Summary:    Development files for %{name}
Group:      System/Libraries/C_C++
Requires:   %{libname} = %{EVRD}

%description -n %{libname}-devel
Development files (Headers etc.) for %{name}

# ───────────────────────────────────────────────────────────────────────────── #

%prep
%autosetup -p1

# ───────────────────────────────────────────────────────────────────────────── #

%build
%make_build \
        CC="%{__cc}" \
        CFLAGS="%{optflags}" \
        LDFLAGS="%{build_ldflags}" \
        PREFIX="%{_prefix}" \
        LIBDIR="%{_libdir}" 


# ───────────────────────────────────────────────────────────────────────────── #

%install
%make_install \
    CC="%{__cc}" \
    CFLAGS="%{optflags}" \
    LDFLAGS="%{build_ldflags}" \
    PREFIX="%{_prefix}" \
    LIBDIR="%{_libdir}" \
    PARSER_URL="%{url}"

install -d %{buildroot}%{_libdir}/tree_sitter

install -d %{buildroot}%{_datadir}/tree-sitter/queries/%{tslanguage}

install -m644 queries/vimdoc/*.scm \
    %{buildroot}%{_datadir}/tree-sitter/queries/%{tslanguage}/


libs=$(ls "%{buildroot}%{_libdir}" | \
    sed "/libtree-sitter-%{tslanguage}[^.]*\.so\.[0-9][0-9]*$/!d")

for lib in $libs; do
    shortname=$(echo "$lib" | sed "s/libtree-sitter-\(%{tslanguage}[^.]*\).*$/\1/")
    ln -sr "%{buildroot}%{_libdir}/${lib}" \
        "%{buildroot}%{_libdir}/tree_sitter/${shortname}.so"
done


# ───────────────────────────────────────────────────────────────────────────── #

%files
%license LICENSE*
%doc README*
%{_datadir}/tree-sitter/queries/%{tslanguage}/

# ───────────────────────────────────────────────────────────────────────────── #

%files -n %{libname}
%{_libdir}/*.so.*
%{_libdir}/tree_sitter/*.so

# ───────────────────────────────────────────────────────────────────────────── #

%files -n %{libname}-devel
%{_includedir}/tree_sitter/tree-sitter-vimdoc.h
%{_libdir}/libtree-sitter-vimdoc.so
%{_libdir}/pkgconfig/tree-sitter-vimdoc.pc

# ───────────────────────────────────────────────────────────────────────────── #

%files -n %{libname}-static
%{_libdir}/libtree-sitter-vimdoc*.a


