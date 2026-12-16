import React from 'react';
import "./css/toc.scss"
import chapters from "./chapters.json"
import {bookState} from "./book/store";
import terms from "./terms.json"
import {LoadProgressButton, SaveProgressButton} from "./ProgressButtons";
import {CourseHeader} from "./App";
import {SiteFooter} from "./Layout";
import {FontAwesomeIcon} from "@fortawesome/react-fontawesome";
import {faArrowRight, faCheck} from "@fortawesome/free-solid-svg-icons";

const pageStatus = (slug) => {
  const page = bookState.pages[slug];
  const stepName = bookState.user.pagesProgress[slug]?.step_name;
  if (!page || !stepName) {
    return "new";
  }
  const steps = page.steps;
  if (stepName === steps[steps.length - 1].name) {
    // Sider med bare ett steg regnes som fullført når eleven har kommet forbi dem.
    const currentPage = bookState.pages[bookState.user.pageSlug];
    if (steps.length > 1 || (currentPage && page.index < currentPage.index)) {
      return "done";
    }
    return "new";
  }
  return stepName === steps[0].name ? "new" : "started";
};

export const TableOfContents = () => {
  const current = bookState.user.pageSlug;
  const allPages = chapters.flatMap(chapter => chapter.pages);
  const doneCount = allPages.filter(page => pageStatus(page.slug) === "done").length;
  const currentPage = allPages.find(page => page.slug === current);
  const percent = Math.round(100 * doneCount / allPages.length);
  const showLevels = new Set(chapters.map(chapter => chapter.level)).size > 1;

  return (
    <div className="course-app toc-app">
      <CourseHeader user={bookState.user}/>
      <main className="toc">
        <section className="toc-hero">
          <div className="toc-container">
            <p className="toc-kicker">Python-kurset</p>
            <h1>{terms.table_of_contents}</h1>
            <div className="toc-intro" dangerouslySetInnerHTML={{__html: terms.toc_instructions}}/>

            <div className="toc-summary">
              <div className="toc-progress">
                <div className="toc-progress-text">
                  <strong>{doneCount} av {allPages.length} sider fullført</strong>
                  <span>{percent} %</span>
                </div>
                <div className="toc-progress-bar" role="progressbar" aria-valuenow={percent} aria-valuemin={0} aria-valuemax={100}>
                  <div style={{width: `${percent}%`}}/>
                </div>
              </div>
              {currentPage &&
                <a className="btn btn-primary toc-continue" href={"#" + currentPage.slug}>
                  Fortsett: <span dangerouslySetInnerHTML={{__html: currentPage.title}}/> <FontAwesomeIcon icon={faArrowRight}/>
                </a>}
            </div>

            <div className="toc-save">
              <p>{terms.progress_only_in_browser}</p>
              <div className="toc-save-buttons">
                <SaveProgressButton className="btn btn-outline-secondary"/>
                <LoadProgressButton/>
              </div>
            </div>
          </div>
        </section>

        <section className="toc-container toc-chapters">
          {chapters.map((chapter, chapterIndex) => {
            const statuses = chapter.pages.map(page => pageStatus(page.slug));
            const chapterDone = statuses.filter(s => s === "done").length;
            const newLevel = showLevels && (chapterIndex === 0 || chapters[chapterIndex - 1].level !== chapter.level);
            return <React.Fragment key={chapter.slug}>
            {newLevel && <h2 className="toc-level" id={"niva-" + chapter.level.toLowerCase()}>{chapter.level}</h2>}
            <article className="toc-chapter">
              <header className="toc-chapter-head">
                <span className="toc-chapter-number">{chapter.number || chapterIndex + 1}</span>
                <div>
                  <h2>{chapter.title}</h2>
                  <p>{chapterDone} av {chapter.pages.length} sider fullført</p>
                </div>
              </header>
              <ol className="toc-pages">
                {chapter.pages.map((page, pageIndex) => {
                  const isCurrent = page.slug === current;
                  const status = statuses[pageIndex];
                  return <li key={page.slug}>
                    <a href={"#" + page.slug}
                       className={`toc-page toc-page-${status}` + (isCurrent ? " is-current" : "")}
                       aria-current={isCurrent ? "page" : undefined}>
                      <span className="toc-page-status" aria-hidden="true">
                        {status === "done" ? <FontAwesomeIcon icon={faCheck}/> : pageIndex + 1}
                      </span>
                      {/* May have HTML generated from markdown */}
                      <span className="toc-page-title" dangerouslySetInnerHTML={{__html: page.title}}/>
                      {isCurrent && <span className="toc-page-badge">Du er her</span>}
                    </a>
                  </li>;
                })}
              </ol>
            </article>
            </React.Fragment>;
          })}
        </section>
      </main>
      <SiteFooter/>
    </div>
  );
};
