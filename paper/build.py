import re
K={'Greenberg':'greenberg','Næss':'naess','Tokizaki and Kuwana':'tk','Samvelian and Tseng':'st','Heap':'heap','Ordóñez':'ordonez','Savoia and Manzini':'sm','Baldi and Savoia':'bs','Savoia and Baldi':'sb','Manzini and Pescarini':'mp','Miller and Sag':'ms','Solà':'sola','Abels and Neeleman':'an','Abels':'abels','Barbiers et al.':'barbiers','Cinque':'cinque','Cardinaletti and Starke':'cs','Montague':'montague','Curry':'curry','de Groote':'degroote','Dryer':'dryer','Fox and Pesetsky':'fp','Hawkins':'hawkins','Kayne':'kayne','Kirby':'kirby','Lambek':'lambek','Medeiros':'medeiros','Morrill et al.':'morrill','Muskens':'muskens','Nilsen':'nilsen','Oehrle':'oehrle','Seki et al.':'seki','Weir and Joshi':'wj','Shieber':'shieber','Stabler':'stabler','Steedman':'steedman','Talman and Chatzikyriakidis':'tc','Van Craenenbroeck et al.':'vc'}
N='|'.join(re.escape(k) for k in sorted(K,key=len,reverse=True))
def cite(t):
    ys=lambda n,y:','.join(K[n]+x.strip()[:4] for x in y.split(','))
    t=re.sub(rf"\b({N})('s)? \(((?:\d{{4}}(?:, )?)+)((?:, |:)[^()]*)?\)",lambda m:(f"\\citeauthor{{{ys(m[1],m[3])}}}'s \\citeyearpar{{{ys(m[1],m[3])}}}" if m[2] else f"\\citet{('['+m[4].strip(', ')+']') if m[4] else ''}{{{ys(m[1],m[3])}}}"),t)
    t=re.sub(rf"\b({N}),? (\d{{4}}(?:, \d{{4}})*)",lambda m:f"\\citealp{{{ys(m[1],m[2])}}}",t)
    return t
body=cite(re.sub(r'^\\deriv\{(\w+)\}$',r'\\begin{center}\\deriv\1\\end{center}',open('new.txt').read(),flags=re.M))
pre=r'''\documentclass[11pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern,microtype,amsmath,amssymb,amsthm,booktabs,longtable,tikz,bussproofs,gb4e}
\noautomath
\usepackage[margin=2.7cm]{geometry}
\usepackage[round]{natbib}
\usepackage[hidelinks]{hyperref}
\newtheorem{theorem}{Theorem}
\newtheorem{principle}{Principle}
\newtheorem{proposition}[theorem]{Proposition}
\newtheorem{corollary}[theorem]{Corollary}
% The connective: x \wants y wants an x and gives a y. Change it here, for example to \mathbin{\bullet}.
\newcommand{\wants}{\multimap}
\newcommand{\word}[1]{\emph{#1}}
\newcommand{\basic}{\textsc{basic}}
\newcommand{\lifted}{\textsc{lifted}}
\newcommand{\elim}{$\wants$E}
\newcommand{\lift}{\textsc{lift}}
\newcommand{\comp}{\textsc{comp}}
\newcommand{\script}[1]{\href{https://github.com/OllieNilsen/universal-20/blob/main/python/\detokenize{#1}}{\texttt{\detokenize{#1}}}}
\EnableBpAbbreviations
\def\defaultHypSeparation{\hskip .16in}
\def\ScoreOverhang{2pt}
\def\labelSpacing{3pt}
\def\extraVskip{3.5pt}
% Links: each need is joined to what meets it.
\newcommand{\linkword}[4]{\node[anchor=base] at (#1,.55) {\word{#2}};\node[anchor=base] (#3) at (#1,0) {$#4$};}
\newcommand{\linkarc}[4]{\draw (#1,-.12) to[out=-90,in=-90,looseness=#4] (#2,-.12);}
\newcommand{\linksyoruba}{\begin{tikzpicture}[baseline]
\linkword{0}{books}{a}{n_0}\linkword{1.4}{red}{b}{n_0\wants n_1}\linkword{3.1}{three}{c}{n_1\wants n_2}\linkword{4.8}{these}{d}{n_2\wants n_3}
\linkarc{0}{1}{}{.9}\linkarc{1.85}{2.7}{}{.9}\linkarc{3.55}{4.4}{}{.9}
\end{tikzpicture}}
\newcommand{\linksenglish}{\begin{tikzpicture}[baseline]
\linkword{0}{these}{d}{n_2\wants n_3}\linkword{1.7}{three}{c}{n_1\wants n_2}\linkword{3.4}{red}{b}{n_0\wants n_1}\linkword{4.8}{books}{a}{n_0}
\linkarc{-.4}{2.15}{}{.7}\linkarc{1.3}{3.85}{}{.7}\linkarc{3}{4.8}{}{.7}
\end{tikzpicture}}
\input{derivations}
\input{appendix}
\title{From Universal 20 to Holmberg's Generalization\\[4pt]\large Base order in noun phrases, verb clusters, clauses and clitics}
\author{Øystein Nilsen}
\date{Draft, 24 December 2026. Computation and drafting by Claude (Anthropic).}
\begin{document}
\maketitle
'''
open('main.tex','w').write(pre+re.sub(r'\n{3,}','\n\n',body)+'\n\\end{document}\n')
