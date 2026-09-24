using System;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Runtime.InteropServices;
using System.Windows.Forms;

public class AnimWallpaper : Form
{
    [DllImport("user32.dll", SetLastError = true)]
    static extern IntPtr FindWindow(string cls, string name);
    [DllImport("user32.dll", SetLastError = true)]
    static extern IntPtr FindWindowEx(IntPtr p, IntPtr c, string cls, string name);
    [DllImport("user32.dll")]
    static extern IntPtr SendMessageTimeout(IntPtr h, uint msg, IntPtr w, IntPtr l,
        uint flags, uint timeout, out IntPtr res);
    [DllImport("user32.dll", SetLastError = true)]
    static extern bool EnumWindows(EnumWinProc p, IntPtr l);
    delegate bool EnumWinProc(IntPtr h, IntPtr l);
    [DllImport("user32.dll", SetLastError = true)]
    static extern IntPtr SetParent(IntPtr c, IntPtr p);
    [DllImport("user32.dll", SetLastError = true)]
    static extern IntPtr GetParent(IntPtr h);

    static IntPtr workerw = IntPtr.Zero;

    Timer timer;
    double t = 0;
    Random rnd = new Random(21);
    PointF[] stars;
    float[] tw;

    struct Ribbon { public Color c; public float y0, amp, fr, ph, sp; }

    Ribbon[] ribbons = new Ribbon[] {
        new Ribbon { c = Color.FromArgb(0, 220, 255),   y0 = 0.30f, amp = 70, fr = 0.006f, ph = 0.0f, sp = 0.9f },
        new Ribbon { c = Color.FromArgb(150, 90, 255),  y0 = 0.42f, amp = 90, fr = 0.004f, ph = 2.1f, sp = 0.6f },
        new Ribbon { c = Color.FromArgb(255, 60, 160),  y0 = 0.55f, amp = 75, fr = 0.005f, ph = 4.2f, sp = 0.75f },
        new Ribbon { c = Color.FromArgb(0, 255, 190),   y0 = 0.66f, amp = 60, fr = 0.007f, ph = 1.2f, sp = 1.1f },
        new Ribbon { c = Color.FromArgb(80, 140, 255),  y0 = 0.78f, amp = 80, fr = 0.005f, ph = 3.0f, sp = 0.5f },
    };

    public AnimWallpaper()
    {
        Rectangle s = Screen.PrimaryScreen.Bounds;
        FormBorderStyle = FormBorderStyle.None;
        ShowInTaskbar = false;
        StartPosition = FormStartPosition.Manual;
        Location = s.Location;
        Size = s.Size;
        DoubleBuffered = true;
        SetStyle(ControlStyles.AllPaintingInWmPaint | ControlStyles.UserPaint |
                 ControlStyles.OptimizedDoubleBuffer, true);
        Opacity = 0; // invisible tant que pas accroche derriere les icones

        stars = new PointF[120];
        tw = new float[120];
        for (int i = 0; i < 120; i++)
        {
            stars[i] = new PointF((float)rnd.NextDouble() * s.Width,
                                  (float)rnd.NextDouble() * s.Height);
            tw[i] = (float)rnd.NextDouble() * 6.28f;
        }

        timer = new Timer();
        timer.Interval = 33;
        timer.Tick += (o, e) => { t += 0.033; Invalidate(); };
        timer.Start();
    }

    protected override void OnShown(EventArgs e)
    {
        base.OnShown(e);
        // Securite : si l'accrochage echoue, on quitte au lieu de recouvrir l'ecran
        if (PinBehindIcons())
            Opacity = 1;
        else
            Close();
    }

    // Accroche au conteneur qui possede les icones du bureau. Retourne false si echec.
    static bool PinBehindIcons()
    {
        IntPtr progman = FindWindow("Progman", null);
        if (progman == IntPtr.Zero) return false;
        IntPtr res;
        SendMessageTimeout(progman, 0x052C, IntPtr.Zero, IntPtr.Zero, 0, 1000, out res);
        workerw = IntPtr.Zero;
        EnumWindows((top, l) =>
        {
            IntPtr view = FindWindowEx(top, IntPtr.Zero, "SHELLDLL_DefView", null);
            if (view != IntPtr.Zero)
                workerw = GetParent(view); // le parent de la vue icones = le bon WorkerW
            return true;
        }, IntPtr.Zero);
        return workerw != IntPtr.Zero;
    }

    float WaveY(Ribbon r, float x)
    {
        return r.y0 * Height + r.amp *
            (float)Math.Sin(x * r.fr + r.ph + t * r.sp);
    }

    protected override void OnPaint(PaintEventArgs e)
    {
        Graphics g = e.Graphics;
        g.SmoothingMode = SmoothingMode.AntiAlias;
        g.Clear(Color.FromArgb(4, 4, 12));

        // etoiles scintillantes
        for (int i = 0; i < stars.Length; i++)
        {
            int a = 30 + (int)(70 * (0.5 + 0.5 * Math.Sin(t * 2 + tw[i])));
            using (Brush b = new SolidBrush(Color.FromArgb(a, 255, 255, 255)))
                g.FillEllipse(b, stars[i].X, stars[i].Y, 2, 2);
        }

        // rubans
        foreach (Ribbon r in ribbons)
        {
            int n = Width / 8 + 2;
            PointF[] pts = new PointF[n];
            for (int i = 0; i < n; i++)
            {
                float x = i * 8 - 10;
                pts[i] = new PointF(x, WaveY(r, x));
            }
            float[] widths = { 52, 30, 14 };
            int[] alphas = { 12, 26, 60 };
            for (int k = 0; k < 3; k++)
            {
                using (Pen p = new Pen(Color.FromArgb(alphas[k], r.c), widths[k]))
                {
                    p.LineJoin = LineJoin.Round;
                    g.DrawCurve(p, pts);
                }
            }
            using (Pen core = new Pen(Color.FromArgb(210, r.c), 3))
                g.DrawCurve(core, pts);
        }
    }

    protected override CreateParams CreateParams
    {
        get
        {
            CreateParams cp = base.CreateParams;
            cp.ExStyle |= 0x80; // WS_EX_TOOLWINDOW : pas d'icone, pas d'alt-tab
            return cp;
        }
    }

    [STAThread]
    static void Main()
    {
        Application.EnableVisualStyles();
        AnimWallpaper f = new AnimWallpaper();
        f.Load += (o, e) =>
        {
            if (PinBehindIcons())
                SetParent(f.Handle, workerw);
            // sinon OnShown fermera la fenetre (securite)
        };
        Application.Run(f);
    }
}
