import { Button } from "@/components/ui/button";
import { Checkbox } from "@/components/ui/checkbox";
import {
  Field,
  FieldDescription,
  FieldGroup,
  FieldLabel,
  FieldLegend,
  FieldSet,
} from "@/components/ui/field";
import { Input } from "@/components/ui/input";
import { RadioGroup, RadioGroupItem } from "@/components/ui/radio-group";
import { Textarea } from "@/components/ui/textarea";

export function VolunteerForm() {
  return (
    <div className="flex w-full flex-col items-center gap-3 p-6">
      <h1 className="text-forest text-2xl font-bold">
        ZARAR FOUNDATION - VOLUNTEER FORM
      </h1>
      <p>
        Volunteer today and your application will be reviewed by an
        administrator!
      </p>
      <form className="flex w-full flex-col gap-6 rounded-xl border p-3 text-black">
        <div className="flex w-full flex-row gap-3">
          <Field className="w-full">
            <FieldLabel htmlFor="first-name">First Name</FieldLabel>
            <Input id="first-name" />
          </Field>
          <Field className="w-full">
            <FieldLabel htmlFor="last-name">Last Name</FieldLabel>
            <Input id="last-name" />
          </Field>
        </div>
        <Field className="w-full">
          <FieldLabel htmlFor="email">Email</FieldLabel>
          <Input id="email" />
        </Field>
        <Field className="w-full">
          <FieldLabel htmlFor="phone">Phone Number</FieldLabel>
          <Input id="phone" />
        </Field>
        <Field className="w-full">
          <FieldLabel htmlFor="occupation">Occupation</FieldLabel>
          <Input id="occupation" />
        </Field>
        <Field className="w-full">
          <FieldLabel htmlFor="skills">Skills</FieldLabel>
          <FieldDescription>
            Please briefly describe your skills (in less than 250 words).
          </FieldDescription>
          <Textarea id="skills" />
        </Field>
        <FieldSet>
          <FieldLegend variant="label">Availability</FieldLegend>
          <FieldDescription>
            How many hours per week are you available to volunteer?
          </FieldDescription>
          <RadioGroup className="gap-3">
            <Field orientation="horizontal">
              <RadioGroupItem id="5-10" value="5-10" />
              <FieldLabel htmlFor="5-10" className="font-normal">
                5-10 hours
              </FieldLabel>
            </Field>
            <Field orientation="horizontal">
              <RadioGroupItem id="10-15" value="10-15" />
              <FieldLabel htmlFor="10-15" className="font-normal">
                10-15 hours
              </FieldLabel>
            </Field>
            <Field orientation="horizontal">
              <RadioGroupItem id="15-20" value="15-20" />
              <FieldLabel htmlFor="15-20" className="font-normal">
                15-20 hours
              </FieldLabel>
            </Field>
            <Field orientation="horizontal">
              <RadioGroupItem id="20-25" value="20-25" />
              <FieldLabel htmlFor="20-25" className="font-normal">
                20-25 hours
              </FieldLabel>
            </Field>
            <Field orientation="horizontal">
              <RadioGroupItem id="25+" value="25+" />
              <FieldLabel htmlFor="25+" className="font-normal">
                25+ hours
              </FieldLabel>
            </Field>
          </RadioGroup>
        </FieldSet>
        <FieldSet className="gap-3">
          <FieldLegend variant="label">Volunteering</FieldLegend>
          <FieldDescription>
            Which of the following are you interested in volunteering?
          </FieldDescription>
          <Field orientation="horizontal">
            <Checkbox id="fundraising" />
            <FieldLabel htmlFor="fundraising" className="font-normal">
              Fundraising
            </FieldLabel>
          </Field>
          <Field orientation="horizontal">
            <Checkbox id="programs" />
            <FieldLabel htmlFor="programs" className="font-normal">
              Programs
            </FieldLabel>
          </Field>
          <Field orientation="horizontal">
            <Checkbox id="office-support" />
            <FieldLabel htmlFor="office-support" className="font-normal">
              Office Support
            </FieldLabel>
          </Field>
          <Field orientation="horizontal">
            <Checkbox id="raise-awareness" />
            <FieldLabel htmlFor="raise-awareness" className="font-normal">
              Raise Awareness
            </FieldLabel>
          </Field>
          <Field orientation="horizontal">
            <Checkbox id="marketing" />
            <FieldLabel htmlFor="marketing" className="font-normal">
              Marketing
            </FieldLabel>
          </Field>
          <Field orientation="horizontal">
            <Checkbox id="other" />
            <FieldLabel htmlFor="other" className="font-normal">
              Other
            </FieldLabel>
          </Field>
        </FieldSet>
        <Field orientation="horizontal" className="w-fit">
          <FieldLabel>I agree to the privacy policy</FieldLabel>
          <Checkbox id="terms-and-conditions" />
        </Field>
        <Button>Submit</Button>
      </form>
    </div>
  );
}
