# Pictures for gallery links

When someone shares a link to one of the galleries on www.gregorydiamondphotography.com, the message shows a picture from that gallery. This repository picks it: a new one for each gallery every day.

- **Today's pictures:** https://stinkmoon.github.io/gallery-link-pictures/
- **When:** about 9:17 UTC, which is 4:17 AM in New York in winter and 5:17 AM in summer. GitHub can be late.
- **How:** `.github/workflows/daily.yml` runs `list.mjs`, which reads the list of pictures from the live site's own files, and `pick.py`, which picks and saves one per gallery. Each gallery is shuffled and gone through once before any picture comes back. New pictures on the site are included without a change here. Pictures are never cropped or enlarged; upright and small ones stand on white.
- **Who uses it:** each gallery page in liveBooks has an HTML block with one line, such as `<meta property="og:image" content="https://stinkmoon.github.io/gallery-link-pictures/kobe.jpg">`.
- **To leave a picture out:** add a line to `leave-out.txt`.
- **To pick again now:** Actions, "A new picture for each gallery link", Run workflow. On the same day it picks the same pictures.
- **The front page** always shows `fixed/front-page.jpg`.

If the job stops, the last pictures stay. The site itself is in [Website-rebuild](https://github.com/stinkmoon/Website-rebuild) and doesn't depend on this.

Never rename this repository or make it private: the links would lose their pictures. Keep every note here fit for the public. Greg decides what changes.
