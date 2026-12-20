#include <stdio.h>
#include <stdlib.h>

typedef struct { int rev; long k; char c; long m; } Op;
typedef struct { long *v; size_t n, cap; } Set;

static int cmp(const void *a, const void *b)
{
    long x = *(const long *)a, y = *(const long *)b;
    return (x > y) - (x < y);
}

static void push(Set *s, long x)
{
    if (s->n == s->cap) {
        s->cap = s->cap ? s->cap * 2 : 16;
        s->v = realloc(s->v, s->cap * sizeof(long));
    }
    s->v[s->n++] = x;
}

static void dedup(Set *s)
{
    size_t j = 0;
    qsort(s->v, s->n, sizeof(long), cmp);
    for (size_t i = 0; i < s->n; i++)
        if (i == 0 || s->v[i] != s->v[i - 1])
            s->v[j++] = s->v[i];
    s->n = j;
}

static int cond(const Op *o, long x) { return o->c == '<' ? x < o->m : x > o->m; }
static long fwd(const Op *o, long x)  { return o->rev ? o->k - x : x + o->k; }
static long inv(const Op *o, long y)  { return o->rev ? o->k - y : y - o->k; }

static int parse(const char *line, Op *o)
{
    const char *p = line;
    char s;
    long n;
    int off = 0;

    *o = (Op){0};
    if (sscanf(p, " acc = %n", &off), !off) return 0;
    p += off;
    if (sscanf(p, "acc %c %ld%n", &s, &n, &off) == 2) {
        o->k = s == '-' ? -n : n;
    } else if (sscanf(p, "%ld - acc%n", &n, &off) == 1) {
        o->rev = 1;
        o->k = n;
    } else
        return 0;
    p += off;
    sscanf(p, " if acc %c %ld", &o->c, &o->m);
    return 1;
}

int main(void)
{
    FILE *f = fopen("input.txt", "r");
    Op ops[1024];
    size_t nops = 0;
    char line[256];
    Set cur = {0}, next;

    if (!f) { perror("input.txt"); return 1; }
    while (fgets(line, sizeof line, f) && nops < 1024)
        if (parse(line, &ops[nops])) nops++;
    fclose(f);

    push(&cur, 2026);
    for (size_t i = nops; i-- > 0;) {
        const Op *o = &ops[i];
        next = (Set){0};
        for (size_t j = 0; j < cur.n; j++) {
            long y = cur.v[j], x = inv(o, y);
            if (!o->c || cond(o, x)) push(&next, x);
            if (o->c && !cond(o, y)) push(&next, y);
        }
        dedup(&next);
        free(cur.v);
        cur = next;
        fprintf(stderr, "%zu/%zu %zu\n", nops - i, nops, cur.n);
    }
    for (size_t i = 0; i < cur.n; i++)
        printf("%ld\n", cur.v[i]);
    printf("%zu\n", cur.n);
    free(cur.v);
    return 0;
}
