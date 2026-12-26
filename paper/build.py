import re
K={'Haeberli and Pintzuk': 'hp', 'Haegeman and van Riemsdijk': 'hr', 'Salzmann': 'salzmann', 'Koopman and Szabolcsi': 'ks', 'Greenberg': 'greenberg', 'Girard': 'girard', 'Næss': 'naess', 'Tokizaki and Kuwana': 'tk', 'Samvelian and Tseng': 'st', 'Heap': 'heap', 'Ordóñez': 'ordonez', 'Savoia and Manzini': 'sm', 'Baldi and Savoia': 'bs', 'Savoia and Baldi': 'sb', 'Manzini and Pescarini': 'mp', 'Miller and Sag': 'ms', 'Solà': 'sola', 'Abels and Neeleman': 'an', 'Abels': 'abels', 'Barbiers et al.': 'barbiers', 'Cinque': 'cinque', 'Cardinaletti and Starke': 'cs', 'Montague': 'montague', 'Moortgat': 'moortgat', 'Curry': 'curry', 'de Groote': 'degroote', 'Dryer': 'dryer', 'Fox and Pesetsky': 'fp', 'Hawkins': 'hawkins', 'Kayne': 'kayne', 'Kirby': 'kirby', 'Lambek': 'lambek', 'Medeiros': 'medeiros', 'Morrill et al.': 'morrill', 'Muskens': 'muskens', 'Nilsen': 'nilsen', 'Oehrle': 'oehrle', 'Seki et al.': 'seki', 'Weir and Joshi': 'wj', 'Shieber': 'shieber', 'Stabler': 'stabler', 'Steedman': 'steedman', 'Talman and Chatzikyriakidis': 'tc', 'Van Craenenbroeck et al.': 'vc', 'Williams': 'williams'}
N='|'.join(re.escape(k) for k in sorted(K,key=len,reverse=True))
def cite(t):
    ys=lambda n,y:','.join(K[n]+x.strip()[:4] for x in y.split(','))
    t=re.sub(rf"\b({N})('s)? \(((?:\d{{4}}(?:, )?)+)((?:, |:)[^()]*)?\)",lambda m:(f"\\citeauthor{{{ys(m[1],m[3])}}}'s \\citeyearpar{{{ys(m[1],m[3])}}}" if m[2] else f"\\citet{('['+m[4].strip(', ')+']') if m[4] else ''}{{{ys(m[1],m[3])}}}"),t)
    t=re.sub(rf"\b({N}),? (\d{{4}}(?:, \d{{4}})*)",lambda m:f"\\citealp{{{ys(m[1],m[2])}}}",t)
    return t
body=cite(re.sub(r'^\\deriv\{(\w+)\}$',r'\\begin{center}\\deriv\1\\end{center}',re.sub(r'^@(\S+)$',lambda m:open(m[1]).read(),open('new.txt').read(),flags=re.M),flags=re.M))
pre=r'''\documentclass[11pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern,microtype,amsmath,amssymb,amsthm,array,booktabs,longtable,tikz,bussproofs,gb4e}
\noautomath
\usepackage[margin=2.7cm]{geometry}
\usepackage[round]{natbib}
\usepackage{xcolor}
\usepackage[colorlinks,allcolors=black,urlcolor=blue!60!black]{hyperref}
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
# The section on Hungarian is kept in hungarian.txt. It is part of the paper, and also a note of its own, hungarian.tex.
# Build main.tex first: the note takes the numbers of sections and tables in the paper from main.aux.
note=cite(open('hungarian.txt').read()).replace('\\subsection{Hungarian}\n\\label{sec:hungarian}\n','')
note=re.sub(r'^\\emph\{([^}]*)\.\} ',r'\\section*{\1}\n',note,flags=re.M)
head=pre.replace('\\title{',"\\usepackage{xr}\n\\externaldocument[main-]{main}\n\\title{").replace("From Universal 20 to Holmberg's Generalization\\\\[4pt]\\large Base order in noun phrases, verb clusters, clauses and clitics",'Order in Hungarian verb clusters')
intro=r'''This note is also section~\ref{sec:hungarian} of \emph{From Universal 20 to Holmberg's Generalization}. Numbers of sections and tables refer to that paper. The grammar has one principle of order: whatever wants an argument comes after it. There are two ways of combining a verb with the phrase it wants. In a \emph{basic} step, the verb is the functor, and hence it comes last. In a \emph{lifted} step, the phrase is lifted, so that it wants the verb, and hence the verb comes first. A lifted phrase takes one step of the hierarchy at a time, that is, a single word that wants a level, such as a verb that wants the verb phrase below it. No 213 is the theorem that the orders derived never have a 2-1-3 pattern: a word, then one that is higher in the hierarchy, then one that is lower than both. A word can also \emph{wait}, which means that it combines in one place and is pronounced in another, where it \emph{lands}.

'''
open('hungarian.tex','w').write(head+re.sub(r'\n{3,}','\n\n',re.sub(r'\\ref\{(sec|tab):',r'\\ref{main-\1:',intro+note))+'\n\\bibliographystyle{plainnat}\n\\bibliography{refs}\n\\end{document}\n')
open('main.tex','w').write(pre+re.sub(r'\n{3,}','\n\n',body)+'\n\\end{document}\n')
