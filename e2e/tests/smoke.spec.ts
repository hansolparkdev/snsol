import { expect, test } from "@playwright/test";

test("홈페이지 접속 스모크", async ({ page }) => {
  await page.goto("/");
  await expect(page).toHaveTitle(/.+/);
});
