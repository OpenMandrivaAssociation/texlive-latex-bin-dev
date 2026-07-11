%global tl_name latex-bin-dev
%global tl_revision 77830

Name:		texlive-%{tl_name}
Version:	%{tl_revision}
Release:	1
Summary:	LaTeX pre-release executables and formats
Group:		Publishing
URL:		https://www.ctan.org/pkg/latex-bin-dev
License:	LPPL
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/latex-bin-dev.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/latex-bin-dev.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Requires:	texlive(babel)
Requires:	texlive(cm)
Requires:	texlive(dehyph)
Requires:	texlive(hyph-utf8)
Requires:	texlive(hyphen-base)
Requires:	texlive(knuth-lib)
Requires:	texlive(l3backend-dev)
Requires:	texlive(l3kernel-dev)
Requires:	texlive(latex-base-dev)
Requires:	texlive(latex-bin-dev.bin)
Requires:	texlive(latex-firstaid-dev)
Requires:	texlive(latex-fonts)
Requires:	texlive(latex-graphics-dev)
Requires:	texlive(latexconfig)
Requires:	texlive(lm)
Requires:	texlive(luahbtex)
Requires:	texlive(luaotfload)
Requires:	texlive(luatex)
Requires:	texlive(pdftex)
Requires:	texlive(tex-ini-files)
Requires:	texlive(unicode-data)
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
See the latex-base-dev package for information.

