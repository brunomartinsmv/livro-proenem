$pdf_mode = 1;
$out_dir = 'build';
$aux_dir = 'build';

use File::Path qw(make_path);
use File::Spec;
use IPC::Open3 qw(open3);
use Symbol qw(gensym);

make_path($out_dir);
my $tex_cache = File::Spec->rel2abs("$out_dir/tex-cache");
make_path($tex_cache);
$ENV{'TEXMFCACHE'} ||= $tex_cache;
$ENV{'TEXMFVAR'} ||= $tex_cache;

my $path_sep = $^O =~ /MSWin32/i ? ';' : ':';
$ENV{'TEXINPUTS'} = $out_dir . $path_sep . 'src//' . $path_sep . ($ENV{'TEXINPUTS'} || '');

sub sanitizar_versao_latex {
    my ($texto) = @_;
    $texto =~ s/^\s+|\s+$//g;
    $texto =~ s/^v//;
    $texto =~ s/([\\#\$%&_{}])/\\$1/g;
    return $texto;
}

sub detectar_versao_livro {
    if (defined $ENV{'VERSAO_LIVRO'} && $ENV{'VERSAO_LIVRO'} =~ /\S/) {
        my $v = sanitizar_versao_latex($ENV{'VERSAO_LIVRO'});
        return $v if length($v);
    }

    my @comandos = (
        ['git', '-c', 'safe.directory=*', 'describe', '--tags', '--abbrev=0', '--match', 'v[0-9]*'],
        ['git', '-c', 'safe.directory=*', 'describe', '--tags', '--abbrev=0'],
    );

    for my $cmd (@comandos) {
        my $in = gensym;
        my $fh = gensym;
        my $err = gensym;
        my $pid = eval { open3($in, $fh, $err, @$cmd) };
        next unless $pid;
        close($in);
        local $/;
        my $out = <$fh> // '';
        close($fh);
        close($err);
        waitpid($pid, 0);
        if ($? == 0) {
            my $v = sanitizar_versao_latex($out);
            return $v if length($v);
        }
    }

    return 'em desenvolvimento';
}

my $versao_arquivo = File::Spec->catfile($out_dir, 'versao.tex');
my $versao_valor = detectar_versao_livro();
my $versao_conteudo = "% Gerado automaticamente pelo latexmkrc a partir da tag Git.\n"
    . "\\providecommand{\\versaolivro}{$versao_valor}\n";

my $versao_atual = '';
if (open(my $rfh, '<', $versao_arquivo)) {
    local $/;
    $versao_atual = <$rfh> // '';
    close($rfh);
}

if ($versao_atual ne $versao_conteudo) {
    open(my $wfh, '>', $versao_arquivo) or die "Nao foi possivel gravar $versao_arquivo: $!";
    print {$wfh} $versao_conteudo;
    close($wfh);
}
